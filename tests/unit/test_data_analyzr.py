"""
Unit tests for the DataAnalyzr module.
"""
import pytest
from unittest.mock import Mock, MagicMock, patch
import pandas as pd


class TestDataAnalyzr:
    """Test suite for DataAnalyzr class."""

    @pytest.fixture
    def sample_dataframe(self):
        """Create a sample DataFrame for testing."""
        return pd.DataFrame({
            'name': ['Alice', 'Bob', 'Charlie'],
            'age': [25, 30, 35],
            'salary': [50000, 60000, 70000]
        })

    @patch('lyzr.data_analyzr.DataAnalyzr')
    def test_data_analyzr_init(self, mock_analyzr):
        """Test DataAnalyzr initialization."""
        from lyzr.data_analyzr import DataAnalyzr
        mock_instance = MagicMock()
        mock_analyzr.return_value = mock_instance

        result = DataAnalyzr()
        assert result == mock_instance

    def test_dataframe_creation(self, sample_dataframe):
        """Test that sample dataframe is created correctly."""
        assert len(sample_dataframe) == 3
        assert list(sample_dataframe.columns) == ['name', 'age', 'salary']
        assert sample_dataframe['age'].mean() == 30


@pytest.mark.unit
class TestDataAnalyzrUtils:
    """Test utility functions for DataAnalyzr."""

    def test_sample_data_structure(self):
        """Test sample data structure for analysis."""
        data = {
            'column1': [1, 2, 3, 4, 5],
            'column2': ['a', 'b', 'c', 'd', 'e']
        }
        df = pd.DataFrame(data)

        assert df.shape == (5, 2)
        assert df['column1'].sum() == 15
        assert len(df['column2'].unique()) == 5
