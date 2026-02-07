# Contributing to Lyzr

Thank you for your interest in contributing to Lyzr! This document provides guidelines and instructions for contributing.

## Table of Contents

- [Code of Conduct](#code-of-conduct)
- [Getting Started](#getting-started)
- [Development Setup](#development-setup)
- [How to Contribute](#how-to-contribute)
- [Coding Standards](#coding-standards)
- [Testing](#testing)
- [Pull Request Process](#pull-request-process)
- [Reporting Bugs](#reporting-bugs)
- [Feature Requests](#feature-requests)

## Code of Conduct

We are committed to providing a welcoming and inclusive environment. Please be respectful and considerate in all interactions.

## Getting Started

### Prerequisites

- Python 3.9, 3.10, or 3.11
- Git
- pip or conda for package management

### Fork and Clone

1. Fork the repository on GitHub
2. Clone your fork locally:
   ```bash
   git clone https://github.com/YOUR_USERNAME/lyzr.git
   cd lyzr
   ```

3. Add the upstream repository:
   ```bash
   git remote add upstream https://github.com/LyzrCore/lyzr.git
   ```

## Development Setup

1. **Create a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. **Install the package in development mode:**
   ```bash
   pip install -e .
   ```

3. **Install development dependencies:**
   ```bash
   pip install -r requirements-dev.txt
   ```

4. **Install pre-commit hooks (optional but recommended):**
   ```bash
   pre-commit install
   ```

## How to Contribute

### 1. Create a Branch

Create a new branch for your feature or bugfix:

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bugfix-name
```

### 2. Make Your Changes

- Write clear, concise code
- Follow the coding standards (see below)
- Add tests for new functionality
- Update documentation as needed

### 3. Test Your Changes

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=lyzr --cov-report=html

# Check code formatting
black --check lyzr tests

# Run linter
ruff check lyzr tests
```

### 4. Commit Your Changes

Write clear, descriptive commit messages:

```bash
git add .
git commit -m "Add feature: brief description of changes"
```

Good commit message examples:
- `Fix: resolve PDF upload issue for files >10MB`
- `Add: support for Azure OpenAI in ChatBot`
- `Docs: update README with new examples`
- `Test: add unit tests for QABot module`

### 5. Push and Create Pull Request

```bash
git push origin feature/your-feature-name
```

Then create a pull request on GitHub.

## Coding Standards

### Python Style Guide

We follow PEP 8 with some modifications:

- **Line length**: 100 characters maximum
- **Formatting**: Use Black for code formatting
- **Linting**: Use Ruff for linting
- **Type hints**: Add type hints for function signatures

### Code Formatting

Format your code with Black:

```bash
black lyzr tests
```

### Linting

Check your code with Ruff:

```bash
ruff check lyzr tests
```

Fix auto-fixable issues:

```bash
ruff check --fix lyzr tests
```

### Type Hints

Add type hints to all new functions:

```python
from typing import Optional, List

def example_function(
    param1: str,
    param2: Optional[int] = None
) -> List[str]:
    """
    Brief description of function.

    Args:
        param1: Description of param1
        param2: Description of param2

    Returns:
        Description of return value
    """
    return []
```

## Testing

### Writing Tests

- **Location**: Place tests in `tests/unit/` or `tests/integration/`
- **Naming**: Test files should be named `test_*.py`
- **Structure**: Use classes to group related tests
- **Fixtures**: Use pytest fixtures for common setup

Example test:

```python
import pytest
from lyzr import ChatBot

class TestChatBot:
    def test_initialization(self):
        """Test ChatBot initializes correctly."""
        chatbot = ChatBot()
        assert chatbot is not None

    @pytest.mark.requires_api_key
    def test_pdf_chat(self, sample_pdf_path):
        """Test PDF chat functionality."""
        # Test implementation
        pass
```

### Test Coverage

- Aim for **80%+ overall coverage**
- **90%+ coverage** for core modules
- Run coverage reports: `pytest --cov=lyzr --cov-report=html`

## Pull Request Process

### Before Submitting

- [ ] All tests pass locally
- [ ] Code is formatted with Black
- [ ] Linting passes with Ruff
- [ ] New tests added for new functionality
- [ ] Documentation updated if needed
- [ ] CHANGELOG updated (if applicable)

### PR Description Template

```markdown
## Description
Brief description of changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring
- [ ] Other (please describe)

## Related Issues
Fixes #issue_number

## Testing
- [ ] Unit tests added/updated
- [ ] Integration tests added/updated
- [ ] Manual testing performed

## Checklist
- [ ] Code follows project style guidelines
- [ ] Tests pass locally
- [ ] Documentation updated
- [ ] No breaking changes (or documented)
```

### Review Process

1. Maintainers will review your PR
2. Address any requested changes
3. Once approved, a maintainer will merge your PR

## Reporting Bugs

### Before Reporting

1. Check existing issues to avoid duplicates
2. Test with the latest version of Lyzr
3. Gather relevant information

### Bug Report Template

```markdown
**Description**
Clear description of the bug

**To Reproduce**
Steps to reproduce:
1. Step 1
2. Step 2
3. ...

**Expected Behavior**
What you expected to happen

**Actual Behavior**
What actually happened

**Environment**
- Lyzr version:
- Python version:
- OS:
- Additional context:

**Code Sample**
```python
# Minimal code to reproduce the issue
```

**Error Messages/Traceback**
```
Paste error messages here
```
```

## Feature Requests

We welcome feature requests! Please open an issue with:

- **Clear description** of the proposed feature
- **Use case**: Why is this feature needed?
- **Proposed implementation** (if you have ideas)
- **Alternatives considered**

## Questions?

- Join our [Slack community](https://anybodycanai.slack.com)
- Join our [Discord server](https://discord.gg/P6HCMQ9TRX)
- Check the [documentation](https://docs.lyzr.ai/)

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

Thank you for contributing to Lyzr! 🚀
