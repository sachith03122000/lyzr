"""
Unit tests for the LLM Factory module.
"""
import pytest
from unittest.mock import Mock, MagicMock, patch
from lyzr.base.llm import LyzrLLMFactory, DEFAULT_LLM


class TestLyzrLLMFactory:
    """Test suite for LyzrLLMFactory class."""

    @patch('lyzr.base.llm.LiteLLM')
    def test_from_defaults_with_default_model(self, mock_litellm):
        """Test from_defaults with default model."""
        mock_llm = MagicMock()
        mock_litellm.return_value = mock_llm

        result = LyzrLLMFactory.from_defaults()

        mock_litellm.assert_called_once_with(model=DEFAULT_LLM)
        assert result == mock_llm

    @patch('lyzr.base.llm.LiteLLM')
    def test_from_defaults_with_custom_model(self, mock_litellm):
        """Test from_defaults with custom model."""
        mock_llm = MagicMock()
        mock_litellm.return_value = mock_llm

        custom_model = "gpt-3.5-turbo"
        result = LyzrLLMFactory.from_defaults(model=custom_model)

        mock_litellm.assert_called_once_with(model=custom_model)
        assert result == mock_llm

    @patch('lyzr.base.llm.LiteLLM')
    def test_from_defaults_with_kwargs(self, mock_litellm):
        """Test from_defaults with additional kwargs."""
        mock_llm = MagicMock()
        mock_litellm.return_value = mock_llm

        result = LyzrLLMFactory.from_defaults(
            model="gpt-4",
            temperature=0.7,
            max_tokens=1000
        )

        mock_litellm.assert_called_once_with(
            model="gpt-4",
            temperature=0.7,
            max_tokens=1000
        )
        assert result == mock_llm

    @patch('lyzr.base.llm.LiteLLM')
    def test_from_defaults_with_azure_params(self, mock_litellm):
        """Test from_defaults with Azure OpenAI parameters."""
        mock_llm = MagicMock()
        mock_litellm.return_value = mock_llm

        result = LyzrLLMFactory.from_defaults(
            model="azure/gpt-4",
            api_key="test-key",
            api_base="https://test.openai.azure.com"
        )

        mock_litellm.assert_called_once()
        call_kwargs = mock_litellm.call_args[1]
        assert call_kwargs['model'] == "azure/gpt-4"
        assert call_kwargs['api_key'] == "test-key"


@pytest.mark.unit
class TestLyzrLLMFactoryDefaults:
    """Test default behavior of LLM Factory."""

    def test_default_llm_constant(self):
        """Test that DEFAULT_LLM is properly defined."""
        assert DEFAULT_LLM == "gpt-4-0125-preview"
        assert isinstance(DEFAULT_LLM, str)

    @patch('lyzr.base.llm.LiteLLM')
    def test_multiple_llm_creation(self, mock_litellm):
        """Test creating multiple LLM instances."""
        mock_llm1 = MagicMock()
        mock_llm2 = MagicMock()
        mock_litellm.side_effect = [mock_llm1, mock_llm2]

        llm1 = LyzrLLMFactory.from_defaults(model="gpt-3.5-turbo")
        llm2 = LyzrLLMFactory.from_defaults(model="gpt-4")

        assert llm1 == mock_llm1
        assert llm2 == mock_llm2
        assert mock_litellm.call_count == 2
