"""
Unit tests for the ChatBot module.
"""
import pytest
from unittest.mock import Mock, MagicMock, patch
from lyzr.chat.chatbot import ChatBot


class TestChatBot:
    """Test suite for ChatBot class."""

    def test_chatbot_init(self):
        """Test ChatBot initialization."""
        chatbot = ChatBot()
        assert chatbot is not None

    def test_from_instances(self, mock_vector_store_index, mock_service_context):
        """Test ChatBot.from_instances method."""
        mock_chat_engine = MagicMock()
        mock_vector_store_index.as_chat_engine.return_value = mock_chat_engine

        result = ChatBot.from_instances(
            vector_store_index=mock_vector_store_index,
            service_context=mock_service_context
        )

        assert result == mock_chat_engine
        mock_vector_store_index.as_chat_engine.assert_called_once_with(
            service_context=mock_service_context
        )

    @patch('lyzr.chat.chatbot.pdf_chat_')
    def test_pdf_chat_with_defaults(self, mock_pdf_chat, sample_pdf_path):
        """Test pdf_chat with default parameters."""
        mock_chat_engine = MagicMock()
        mock_pdf_chat.return_value = mock_chat_engine

        result = ChatBot.pdf_chat(input_files=[sample_pdf_path])

        assert result == mock_chat_engine
        mock_pdf_chat.assert_called_once()
        call_kwargs = mock_pdf_chat.call_args[1]
        assert call_kwargs['input_files'] == [sample_pdf_path]
        assert call_kwargs['exclude_hidden'] is True
        assert call_kwargs['filename_as_id'] is True
        assert call_kwargs['recursive'] is True

    @patch('lyzr.chat.chatbot.pdf_chat_')
    def test_pdf_chat_with_custom_params(self, mock_pdf_chat, sample_pdf_path):
        """Test pdf_chat with custom parameters."""
        mock_chat_engine = MagicMock()
        mock_pdf_chat.return_value = mock_chat_engine

        custom_llm_params = {"model": "gpt-3.5-turbo", "temperature": 0.7}
        custom_system_prompt = "You are a helpful assistant."

        result = ChatBot.pdf_chat(
            input_files=[sample_pdf_path],
            system_prompt=custom_system_prompt,
            llm_params=custom_llm_params
        )

        assert result == mock_chat_engine
        call_kwargs = mock_pdf_chat.call_args[1]
        assert call_kwargs['system_prompt'] == custom_system_prompt
        assert call_kwargs['llm_params'] == custom_llm_params

    @patch('lyzr.chat.chatbot.docx_chat_')
    def test_docx_chat(self, mock_docx_chat, sample_docx_path):
        """Test docx_chat method."""
        mock_chat_engine = MagicMock()
        mock_docx_chat.return_value = mock_chat_engine

        result = ChatBot.docx_chat(input_files=[sample_docx_path])

        assert result == mock_chat_engine
        mock_docx_chat.assert_called_once()

    @patch('lyzr.chat.chatbot.txt_chat_')
    def test_txt_chat(self, mock_txt_chat, sample_txt_path):
        """Test txt_chat method."""
        mock_chat_engine = MagicMock()
        mock_txt_chat.return_value = mock_chat_engine

        result = ChatBot.txt_chat(input_files=[sample_txt_path])

        assert result == mock_chat_engine
        mock_txt_chat.assert_called_once()

    @patch('lyzr.chat.chatbot.webpage_chat_')
    def test_webpage_chat(self, mock_webpage_chat):
        """Test webpage_chat method."""
        mock_chat_engine = MagicMock()
        mock_webpage_chat.return_value = mock_chat_engine

        test_url = "https://example.com/page"
        result = ChatBot.webpage_chat(url=test_url)

        assert result == mock_chat_engine
        mock_webpage_chat.assert_called_once()

    @patch('lyzr.chat.chatbot.website_chat_')
    def test_website_chat(self, mock_website_chat):
        """Test website_chat method."""
        mock_chat_engine = MagicMock()
        mock_website_chat.return_value = mock_chat_engine

        test_url = "https://example.com"
        result = ChatBot.website_chat(url=test_url)

        assert result == mock_chat_engine
        mock_website_chat.assert_called_once()

    @patch('lyzr.chat.chatbot.youtube_chat_')
    def test_youtube_chat(self, mock_youtube_chat):
        """Test youtube_chat method."""
        mock_chat_engine = MagicMock()
        mock_youtube_chat.return_value = mock_chat_engine

        test_url = "https://youtube.com/watch?v=test123"
        result = ChatBot.youtube_chat(urls=[test_url])

        assert result == mock_chat_engine
        mock_youtube_chat.assert_called_once()


@pytest.mark.unit
class TestChatBotEdgeCases:
    """Test edge cases for ChatBot."""

    @patch('lyzr.chat.chatbot.pdf_chat_')
    def test_pdf_chat_with_none_parameters(self, mock_pdf_chat):
        """Test pdf_chat handles None parameters correctly."""
        mock_chat_engine = MagicMock()
        mock_pdf_chat.return_value = mock_chat_engine

        result = ChatBot.pdf_chat(
            input_files=None,
            llm_params=None,
            vector_store_params=None
        )

        assert result == mock_chat_engine
        call_kwargs = mock_pdf_chat.call_args[1]
        assert call_kwargs['input_files'] is None
        assert call_kwargs['llm_params'] is None
