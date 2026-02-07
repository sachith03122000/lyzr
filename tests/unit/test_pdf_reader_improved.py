"""
Unit tests for the improved PDF reader.

Tests for Issue #51 fix: PDF upload failure for large files.
"""

import pytest
from unittest.mock import Mock, MagicMock, patch
from pathlib import Path
from lyzr.utils.pdf_reader_improved import LyzrPDFReaderImproved


class TestLyzrPDFReaderImproved:
    """Test suite for improved PDF reader."""

    @patch('lyzr.utils.pdf_reader_improved.LayoutPDFReader')
    def test_initialization_default(self, mock_layout_reader):
        """Test reader initialization with default parameters."""
        reader = LyzrPDFReaderImproved()

        assert reader.timeout == 300  # 5 minutes
        assert reader.max_file_size_mb == 50
        assert "lyzr-parse.dev.app.lyzr.ai" in reader.api_url

    @patch('lyzr.utils.pdf_reader_improved.LayoutPDFReader')
    def test_initialization_custom(self, mock_layout_reader):
        """Test reader initialization with custom parameters."""
        custom_url = "https://custom-api.example.com"
        reader = LyzrPDFReaderImproved(
            api_url=custom_url,
            timeout=600,
            max_file_size_mb=100
        )

        assert reader.api_url == custom_url
        assert reader.timeout == 600
        assert reader.max_file_size_mb == 100

    @patch('lyzr.utils.pdf_reader_improved.LayoutPDFReader')
    def test_validate_file_not_found(self, mock_layout_reader):
        """Test validation fails for non-existent file."""
        reader = LyzrPDFReaderImproved()

        with pytest.raises(FileNotFoundError):
            reader._validate_file("/nonexistent/file.pdf")

    @patch('lyzr.utils.pdf_reader_improved.LayoutPDFReader')
    def test_validate_file_wrong_extension(self, mock_layout_reader, tmp_path):
        """Test validation fails for non-PDF file."""
        # Create a non-PDF file
        txt_file = tmp_path / "test.txt"
        txt_file.write_text("not a pdf")

        reader = LyzrPDFReaderImproved()

        with pytest.raises(ValueError, match="must be a PDF"):
            reader._validate_file(str(txt_file))

    @patch('lyzr.utils.pdf_reader_improved.LayoutPDFReader')
    def test_validate_file_too_large(self, mock_layout_reader, tmp_path):
        """Test validation fails for oversized file."""
        # Create a large file
        large_file = tmp_path / "large.pdf"
        large_file.write_bytes(b"0" * (51 * 1024 * 1024))  # 51 MB

        reader = LyzrPDFReaderImproved(max_file_size_mb=50)

        with pytest.raises(ValueError, match="too large"):
            reader._validate_file(str(large_file))

    @patch('lyzr.utils.pdf_reader_improved.LayoutPDFReader')
    def test_load_data_success(self, mock_layout_reader, tmp_path):
        """Test successful PDF loading."""
        # Create a small PDF file
        pdf_file = tmp_path / "test.pdf"
        pdf_file.write_bytes(b"%PDF-1.4 test content")

        # Mock the PDF reader and document
        mock_doc = MagicMock()
        mock_chunk = MagicMock()
        mock_chunk.to_context_text.return_value = "Sample text content"
        mock_doc.chunks.return_value = [mock_chunk]

        mock_reader_instance = MagicMock()
        mock_reader_instance.read_pdf.return_value = mock_doc
        mock_layout_reader.return_value = mock_reader_instance

        reader = LyzrPDFReaderImproved()
        documents = reader.load_data(str(pdf_file))

        assert len(documents) == 1
        assert documents[0].text == "Sample text content"
        assert documents[0].metadata["source"] == str(pdf_file)

    @patch('lyzr.utils.pdf_reader_improved.LayoutPDFReader')
    def test_load_data_with_extra_info(self, mock_layout_reader, tmp_path):
        """Test loading with additional metadata."""
        pdf_file = tmp_path / "test.pdf"
        pdf_file.write_bytes(b"%PDF-1.4 test")

        mock_doc = MagicMock()
        mock_chunk = MagicMock()
        mock_chunk.to_context_text.return_value = "Content"
        mock_doc.chunks.return_value = [mock_chunk]

        mock_reader_instance = MagicMock()
        mock_reader_instance.read_pdf.return_value = mock_doc
        mock_layout_reader.return_value = mock_reader_instance

        reader = LyzrPDFReaderImproved()
        extra_metadata = {"author": "Test Author", "category": "Technical"}
        documents = reader.load_data(str(pdf_file), extra_info=extra_metadata)

        assert documents[0].metadata["author"] == "Test Author"
        assert documents[0].metadata["category"] == "Technical"
        assert documents[0].metadata["source"] == str(pdf_file)

    @patch('lyzr.utils.pdf_reader_improved.LayoutPDFReader')
    def test_load_data_api_failure(self, mock_layout_reader, tmp_path):
        """Test handling of API parsing failure."""
        pdf_file = tmp_path / "test.pdf"
        pdf_file.write_bytes(b"%PDF-1.4 test")

        mock_reader_instance = MagicMock()
        mock_reader_instance.read_pdf.side_effect = Exception("API timeout")
        mock_layout_reader.return_value = mock_reader_instance

        reader = LyzrPDFReaderImproved()

        with pytest.raises(ValueError, match="Failed to parse PDF via API"):
            reader.load_data(str(pdf_file))

    @patch('lyzr.utils.pdf_reader_improved.LayoutPDFReader')
    def test_load_data_empty_result(self, mock_layout_reader, tmp_path):
        """Test handling of empty extraction result."""
        pdf_file = tmp_path / "test.pdf"
        pdf_file.write_bytes(b"%PDF-1.4 test")

        mock_doc = MagicMock()
        mock_doc.chunks.return_value = []  # No chunks

        mock_reader_instance = MagicMock()
        mock_reader_instance.read_pdf.return_value = mock_doc
        mock_layout_reader.return_value = mock_reader_instance

        reader = LyzrPDFReaderImproved()

        with pytest.raises(ValueError, match="No content extracted"):
            reader.load_data(str(pdf_file))

    @patch('lyzr.utils.pdf_reader_improved.LayoutPDFReader')
    def test_load_data_multiple_chunks(self, mock_layout_reader, tmp_path):
        """Test loading PDF with multiple chunks."""
        pdf_file = tmp_path / "test.pdf"
        pdf_file.write_bytes(b"%PDF-1.4 test")

        # Create multiple chunks
        mock_chunks = []
        for i in range(5):
            mock_chunk = MagicMock()
            mock_chunk.to_context_text.return_value = f"Chunk {i} content"
            mock_chunks.append(mock_chunk)

        mock_doc = MagicMock()
        mock_doc.chunks.return_value = mock_chunks

        mock_reader_instance = MagicMock()
        mock_reader_instance.read_pdf.return_value = mock_doc
        mock_layout_reader.return_value = mock_reader_instance

        reader = LyzrPDFReaderImproved()
        documents = reader.load_data(str(pdf_file))

        assert len(documents) == 5
        for i, doc in enumerate(documents):
            assert doc.text == f"Chunk {i} content"


@pytest.mark.unit
class TestPDFReaderConfiguration:
    """Test configuration options for PDF reader."""

    @patch('lyzr.utils.pdf_reader_improved.LayoutPDFReader')
    def test_large_file_support(self, mock_layout_reader):
        """Test support for large files with increased limits."""
        reader = LyzrPDFReaderImproved(
            timeout=600,  # 10 minutes
            max_file_size_mb=100  # 100 MB
        )

        assert reader.timeout == 600
        assert reader.max_file_size_mb == 100

    @patch('lyzr.utils.pdf_reader_improved.LayoutPDFReader')
    def test_custom_api_url(self, mock_layout_reader):
        """Test configuration with custom API URL."""
        custom_url = "https://my-custom-parser.com/api"
        reader = LyzrPDFReaderImproved(api_url=custom_url)

        assert reader.api_url == custom_url
