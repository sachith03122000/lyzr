"""
Unit tests for the QABot module.
"""
import pytest
from unittest.mock import Mock, MagicMock, patch
from lyzr.qa.qa_bot import QABot


class TestQABot:
    """Test suite for QABot class."""

    def test_qabot_init(self):
        """Test QABot initialization."""
        qabot = QABot()
        assert qabot is not None

    def test_from_instances(self, mock_vector_store_index, mock_service_context):
        """Test QABot.from_instances method."""
        mock_query_engine = MagicMock()
        mock_vector_store_index.as_query_engine.return_value = mock_query_engine

        result = QABot.from_instances(
            vector_store_index=mock_vector_store_index,
            service_context=mock_service_context
        )

        assert result == mock_query_engine
        mock_vector_store_index.as_query_engine.assert_called_once_with(
            service_context=mock_service_context
        )

    @patch('lyzr.qa.qa_bot.pdf_rag')
    def test_pdf_qa_with_defaults(self, mock_pdf_rag, sample_pdf_path):
        """Test pdf_qa with default parameters."""
        mock_query_engine = MagicMock()
        mock_pdf_rag.return_value = mock_query_engine

        result = QABot.pdf_qa(input_files=[sample_pdf_path])

        assert result == mock_query_engine
        mock_pdf_rag.assert_called_once()
        call_kwargs = mock_pdf_rag.call_args[1]
        assert call_kwargs['input_files'] == [sample_pdf_path]
        assert call_kwargs['exclude_hidden'] is True
        assert call_kwargs['filename_as_id'] is True

    @patch('lyzr.qa.qa_bot.pdf_rag')
    def test_pdf_qa_with_custom_params(self, mock_pdf_rag, sample_pdf_path):
        """Test pdf_qa with custom parameters."""
        mock_query_engine = MagicMock()
        mock_pdf_rag.return_value = mock_query_engine

        custom_llm_params = {"model": "gpt-4", "temperature": 0.5}
        custom_system_prompt = "Answer questions based on the provided documents."

        result = QABot.pdf_qa(
            input_files=[sample_pdf_path],
            system_prompt=custom_system_prompt,
            llm_params=custom_llm_params,
            recursive=False
        )

        assert result == mock_query_engine
        call_kwargs = mock_pdf_rag.call_args[1]
        assert call_kwargs['system_prompt'] == custom_system_prompt
        assert call_kwargs['llm_params'] == custom_llm_params
        assert call_kwargs['recursive'] is False

    @patch('lyzr.qa.qa_bot.txt_rag')
    def test_txt_qa(self, mock_txt_rag, sample_txt_path):
        """Test txt_qa method."""
        mock_query_engine = MagicMock()
        mock_txt_rag.return_value = mock_query_engine

        result = QABot.txt_qa(input_files=[sample_txt_path])

        assert result == mock_query_engine
        mock_txt_rag.assert_called_once()

    @patch('lyzr.qa.qa_bot.docx_rag')
    def test_docx_qa(self, mock_docx_rag, sample_docx_path):
        """Test docx_qa method."""
        mock_query_engine = MagicMock()
        mock_docx_rag.return_value = mock_query_engine

        result = QABot.docx_qa(input_files=[sample_docx_path])

        assert result == mock_query_engine
        mock_docx_rag.assert_called_once()

    @patch('lyzr.qa.qa_bot.webpage_rag')
    def test_webpage_qa(self, mock_webpage_rag):
        """Test webpage_qa method."""
        mock_query_engine = MagicMock()
        mock_webpage_rag.return_value = mock_query_engine

        test_url = "https://example.com/article"
        result = QABot.webpage_qa(url=test_url)

        assert result == mock_query_engine
        mock_webpage_rag.assert_called_once()

    @patch('lyzr.qa.qa_bot.website_rag')
    def test_website_qa(self, mock_website_rag):
        """Test website_qa method."""
        mock_query_engine = MagicMock()
        mock_website_rag.return_value = mock_query_engine

        test_url = "https://example.com"
        result = QABot.website_qa(url=test_url)

        assert result == mock_query_engine
        mock_website_rag.assert_called_once()

    @patch('lyzr.qa.qa_bot.youtube_rag')
    def test_youtube_qa(self, mock_youtube_rag):
        """Test youtube_qa method."""
        mock_query_engine = MagicMock()
        mock_youtube_rag.return_value = mock_query_engine

        test_url = "https://youtube.com/watch?v=abc123"
        result = QABot.youtube_qa(urls=[test_url])

        assert result == mock_query_engine
        mock_youtube_rag.assert_called_once()

    @patch('lyzr.qa.qa_bot.pdf_rag')
    def test_pdf_qa_with_vector_store_params(self, mock_pdf_rag, sample_pdf_path):
        """Test pdf_qa with custom vector store parameters."""
        mock_query_engine = MagicMock()
        mock_pdf_rag.return_value = mock_query_engine

        vector_params = {"vector_store_type": "ChromaVectorStore"}

        result = QABot.pdf_qa(
            input_files=[sample_pdf_path],
            vector_store_params=vector_params
        )

        assert result == mock_query_engine
        call_kwargs = mock_pdf_rag.call_args[1]
        assert call_kwargs['vector_store_params'] == vector_params


@pytest.mark.unit
class TestQABotEdgeCases:
    """Test edge cases for QABot."""

    @patch('lyzr.qa.qa_bot.pdf_rag')
    def test_pdf_qa_with_retriever_params(self, mock_pdf_rag, sample_pdf_path):
        """Test pdf_qa with custom retriever parameters."""
        mock_query_engine = MagicMock()
        mock_pdf_rag.return_value = mock_query_engine

        retriever_params = {"retriever_type": "CustomRetriever"}

        result = QABot.pdf_qa(
            input_files=[sample_pdf_path],
            retriever_params=retriever_params
        )

        assert result == mock_query_engine
        call_kwargs = mock_pdf_rag.call_args[1]
        assert call_kwargs['retriever_params'] == retriever_params

    @patch('lyzr.qa.qa_bot.pdf_rag')
    def test_pdf_qa_with_input_dir(self, mock_pdf_rag, tmp_path):
        """Test pdf_qa with input directory instead of files."""
        mock_query_engine = MagicMock()
        mock_pdf_rag.return_value = mock_query_engine

        result = QABot.pdf_qa(input_dir=str(tmp_path))

        assert result == mock_query_engine
        call_kwargs = mock_pdf_rag.call_args[1]
        assert call_kwargs['input_dir'] == str(tmp_path)
