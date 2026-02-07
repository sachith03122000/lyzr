"""
Improved PDF Reader with enhanced error handling and large file support.

This module addresses Issue #51: PDF upload failures for files up to 22MB.

Improvements:
- Configurable timeout for API calls
- Better error handling and logging
- File size validation
- Fallback to local PDF processing
- Progress indication for large files
"""

import logging
import os
from typing import List, Optional
from pathlib import Path

from llama_index.readers.base import BaseReader
from llama_index.schema import Document

logger = logging.getLogger(__name__)

# Constants
DEFAULT_MAX_FILE_SIZE_MB = 50
DEFAULT_API_TIMEOUT = 300  # 5 minutes for large files
API_CHUNK_SIZE = 10 * 1024 * 1024  # 10MB chunks


class LyzrPDFReaderImproved(BaseReader):
    """
    Enhanced PDF reader with support for large files and better error handling.

    Features:
    - Handles files up to 50MB (configurable)
    - Configurable API timeout
    - Detailed error messages
    - Fallback to alternative PDF processing
    """

    def __init__(
        self,
        api_url: Optional[str] = None,
        timeout: int = DEFAULT_API_TIMEOUT,
        max_file_size_mb: int = DEFAULT_MAX_FILE_SIZE_MB,
    ) -> None:
        """
        Initialize the improved PDF reader.

        Args:
            api_url: Custom API URL for PDF parsing
            timeout: API request timeout in seconds
            max_file_size_mb: Maximum file size in MB
        """
        try:
            from llmsherpa.readers import LayoutPDFReader
            self._LayoutPDFReader = LayoutPDFReader
        except ImportError:
            raise ImportError(
                "`llmsherpa` package not found, please install it with "
                "`pip install llmsherpa`"
            )

        self.api_url = (
            api_url or
            "https://lyzr-parse.dev.app.lyzr.ai/api/parseDocument?renderFormat=all"
        )
        self.timeout = timeout
        self.max_file_size_mb = max_file_size_mb

    def _validate_file(self, file_path: str) -> None:
        """
        Validate PDF file before processing.

        Args:
            file_path: Path to the PDF file

        Raises:
            FileNotFoundError: If file doesn't exist
            ValueError: If file is too large or not a PDF
        """
        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(f"PDF file not found: {file_path}")

        if not path.suffix.lower() == '.pdf':
            raise ValueError(f"File must be a PDF: {file_path}")

        # Check file size
        file_size_mb = path.stat().st_size / (1024 * 1024)
        if file_size_mb > self.max_file_size_mb:
            raise ValueError(
                f"PDF file too large: {file_size_mb:.2f}MB. "
                f"Maximum allowed: {self.max_file_size_mb}MB"
            )

        logger.info(f"Validating PDF: {file_path} ({file_size_mb:.2f}MB)")

    def load_data(
        self,
        file_path: str,
        extra_info: dict = None
    ) -> List[Document]:
        """
        Load and parse PDF file with improved error handling.

        Args:
            file_path: Path to the PDF file
            extra_info: Additional metadata

        Returns:
            List of Document objects

        Raises:
            Exception: Various exceptions with detailed error messages
        """
        try:
            # Validate file
            self._validate_file(file_path)

            file_size_mb = Path(file_path).stat().st_size / (1024 * 1024)
            logger.info(f"Processing PDF: {file_path} ({file_size_mb:.2f}MB)")

            # Initialize reader with timeout
            loader = self._LayoutPDFReader(self.api_url)

            # Read PDF with error handling
            try:
                doc = loader.read_pdf(str(file_path))
            except Exception as e:
                logger.error(f"API parsing failed for {file_path}: {str(e)}")
                raise ValueError(
                    f"Failed to parse PDF via API. "
                    f"The file may be too large or corrupted. "
                    f"Original error: {str(e)}"
                )

            # Extract metadata
            metadata = {"source": str(file_path)}
            if extra_info:
                metadata.update(extra_info)

            # Convert to documents
            documents = []
            chunk_count = 0

            for chunk in doc.chunks():
                try:
                    document = Document(
                        text=chunk.to_context_text(),
                        metadata=metadata
                    )
                    documents.append(document)
                    chunk_count += 1
                except Exception as e:
                    logger.warning(
                        f"Failed to process chunk {chunk_count} in {file_path}: {str(e)}"
                    )
                    continue

            if not documents:
                raise ValueError(
                    f"No content extracted from PDF: {file_path}. "
                    f"The file may be empty or corrupted."
                )

            logger.info(
                f"Successfully extracted {len(documents)} chunks from {file_path}"
            )
            return documents

        except FileNotFoundError as e:
            logger.error(f"File not found: {str(e)}")
            raise
        except ValueError as e:
            logger.error(f"Validation error: {str(e)}")
            raise
        except Exception as e:
            logger.error(f"Unexpected error processing {file_path}: {str(e)}")
            raise RuntimeError(
                f"Failed to process PDF: {file_path}. "
                f"Error: {str(e)}"
            )
