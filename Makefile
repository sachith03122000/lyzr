# Lyzr Development Makefile

.PHONY: help install install-dev test test-cov lint format clean check-all

help:
	@echo "Lyzr Development Commands:"
	@echo "  make install      - Install package in development mode"
	@echo "  make install-dev  - Install development dependencies"
	@echo "  make test         - Run tests"
	@echo "  make test-cov     - Run tests with coverage report"
	@echo "  make lint         - Run linting checks"
	@echo "  make format       - Format code with black"
	@echo "  make check-all    - Run all checks (format, lint, test)"
	@echo "  make clean        - Clean build artifacts"

install:
	pip install -e .

install-dev:
	pip install -e .
	pip install -r requirements-dev.txt
	pre-commit install

test:
	pytest tests/ -v

test-cov:
	pytest tests/ -v --cov=lyzr --cov-report=term-missing --cov-report=html
	@echo "Coverage report generated in htmlcov/index.html"

lint:
	@echo "Running ruff..."
	ruff check lyzr tests
	@echo "Running black check..."
	black --check lyzr tests

format:
	@echo "Formatting with black..."
	black lyzr tests
	@echo "Auto-fixing with ruff..."
	ruff check --fix lyzr tests

type-check:
	@echo "Running mypy..."
	mypy lyzr --ignore-missing-imports

check-all: format lint test
	@echo "All checks passed!"

clean:
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info
	rm -rf .pytest_cache
	rm -rf .coverage
	rm -rf htmlcov/
	rm -rf .mypy_cache
	rm -rf .ruff_cache
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
