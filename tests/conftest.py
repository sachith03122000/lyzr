"""
Shared pytest fixtures and configuration for Lyzr tests.
"""
import os
import pytest
from unittest.mock import Mock, MagicMock
from typing import List


@pytest.fixture
def mock_openai_api_key(monkeypatch):
    """Mock OpenAI API key for testing."""
    monkeypatch.setenv("OPENAI_API_KEY", "test-api-key-12345")
    return "test-api-key-12345"


@pytest.fixture
def sample_pdf_path(tmp_path):
    """Create a temporary PDF file path for testing."""
    pdf_file = tmp_path / "test.pdf"
    pdf_file.write_text("Sample PDF content")
    return str(pdf_file)


@pytest.fixture
def sample_txt_path(tmp_path):
    """Create a temporary TXT file for testing."""
    txt_file = tmp_path / "test.txt"
    txt_file.write_text("Sample text content for testing.")
    return str(txt_file)


@pytest.fixture
def sample_docx_path(tmp_path):
    """Create a temporary DOCX file path for testing."""
    docx_file = tmp_path / "test.docx"
    docx_file.write_text("Sample DOCX content")
    return str(docx_file)


@pytest.fixture
def mock_llm():
    """Mock LLM instance for testing."""
    llm = MagicMock()
    llm.model = "gpt-4-0125-preview"
    llm.temperature = 0
    return llm


@pytest.fixture
def mock_service_context():
    """Mock ServiceContext for testing."""
    context = MagicMock()
    context.llm = Mock()
    context.embed_model = Mock()
    return context


@pytest.fixture
def mock_vector_store_index():
    """Mock VectorStoreIndex for testing."""
    index = MagicMock()
    index.as_chat_engine = MagicMock()
    index.as_query_engine = MagicMock()
    return index


@pytest.fixture
def mock_documents():
    """Mock document list for testing."""
    doc1 = MagicMock()
    doc1.text = "First document content"
    doc1.metadata = {"source": "doc1.pdf"}

    doc2 = MagicMock()
    doc2.text = "Second document content"
    doc2.metadata = {"source": "doc2.pdf"}

    return [doc1, doc2]


@pytest.fixture
def sample_llm_params():
    """Sample LLM parameters for testing."""
    return {
        "model": "gpt-4-0125-preview",
        "temperature": 0,
    }


@pytest.fixture
def sample_vector_store_params():
    """Sample vector store parameters for testing."""
    return {
        "vector_store_type": "WeaviateVectorStore"
    }
