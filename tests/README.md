# Lyzr Testing Suite

This directory contains the comprehensive testing suite for the Lyzr framework.

## Structure

```
tests/
├── __init__.py
├── conftest.py              # Shared pytest fixtures
├── unit/                    # Unit tests
│   ├── test_chatbot.py
│   ├── test_qabot.py
│   ├── test_llm_factory.py
│   └── test_data_analyzr.py
├── integration/             # Integration tests
└── fixtures/                # Test fixtures and utilities
```

## Running Tests

### Install Test Dependencies

```bash
pip install -r requirements-dev.txt
```

### Run All Tests

```bash
pytest
```

### Run Specific Test Files

```bash
pytest tests/unit/test_chatbot.py
```

### Run with Coverage

```bash
pytest --cov=lyzr --cov-report=html
```

This will generate an HTML coverage report in `htmlcov/index.html`.

### Run Specific Test Markers

```bash
# Run only unit tests
pytest -m unit

# Run only integration tests
pytest -m integration

# Skip slow tests
pytest -m "not slow"
```

## Writing Tests

### Test Structure

Each test file should follow this structure:

```python
"""
Unit tests for the ModuleName.
"""
import pytest
from unittest.mock import Mock, MagicMock, patch


class TestClassName:
    """Test suite for ClassName."""

    def test_method_name(self):
        """Test description."""
        # Arrange
        # Act
        # Assert
        pass
```

### Using Fixtures

Common fixtures are available in `conftest.py`:

```python
def test_example(mock_llm, sample_pdf_path):
    """Example test using fixtures."""
    # Use the fixtures in your test
    pass
```

### Mocking External Dependencies

Always mock external API calls and file I/O:

```python
@patch('lyzr.module.external_api')
def test_with_mock(self, mock_api):
    """Test with mocked external dependency."""
    mock_api.return_value = "expected_result"
    # Your test code
```

## Test Markers

Available pytest markers:

- `@pytest.mark.unit` - Unit tests
- `@pytest.mark.integration` - Integration tests
- `@pytest.mark.slow` - Slow running tests
- `@pytest.mark.requires_api_key` - Tests requiring API keys

## Coverage Goals

We aim for:
- **Overall coverage**: 80%+
- **Core modules**: 90%+
- **Critical paths**: 100%

## CI/CD

Tests run automatically on:
- Push to `main` or `develop` branches
- Pull requests to `main` or `develop`

The CI pipeline runs tests on:
- Python versions: 3.9, 3.10, 3.11
- Operating systems: Ubuntu, macOS, Windows

## Best Practices

1. **Write descriptive test names**: Test names should clearly indicate what is being tested
2. **One assertion per test**: Keep tests focused and simple
3. **Use fixtures**: Reuse common test setup via fixtures
4. **Mock external dependencies**: Tests should be isolated and fast
5. **Test edge cases**: Include tests for error conditions and boundary values
6. **Keep tests maintainable**: Refactor test code just like production code

## Troubleshooting

### Tests Failing Locally

1. Ensure all dependencies are installed: `pip install -r requirements-dev.txt`
2. Check Python version compatibility
3. Clear pytest cache: `pytest --cache-clear`

### Import Errors

Make sure Lyzr is installed in development mode:
```bash
pip install -e .
```

## Contributing

When adding new features:
1. Write tests for new functionality
2. Ensure all tests pass: `pytest`
3. Check coverage: `pytest --cov=lyzr`
4. Run linting: `ruff check lyzr tests`
5. Format code: `black lyzr tests`
