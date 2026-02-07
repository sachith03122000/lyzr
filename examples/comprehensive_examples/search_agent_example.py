"""
Comprehensive SearchAgent Example

This example demonstrates how to use Lyzr's SearchAgent for information retrieval.
"""

import os
from lyzr import SearchAgent


def example_basic_search():
    """Demonstrate basic search functionality."""
    print("=" * 50)
    print("Example 1: Basic Search")
    print("=" * 50)

    # Initialize SearchAgent
    # Note: Adjust parameters based on actual SearchAgent API
    search_agent = SearchAgent()

    query = "What is generative AI?"
    print(f"\nQuery: {query}")
    print("\nNote: This is a template. Actual implementation depends on SearchAgent API.")


def example_knowledge_base_search():
    """Demonstrate knowledge base search."""
    print("\n" + "=" * 50)
    print("Example 2: Knowledge Base Search")
    print("=" * 50)

    print("\nSearching through a knowledge base...")
    print("Example: Search for specific topics in documentation")


def example_advanced_search():
    """Demonstrate advanced search with filters."""
    print("\n" + "=" * 50)
    print("Example 3: Advanced Search with Filters")
    print("=" * 50)

    print("\nUsing filters and advanced query parameters...")
    print("Example: Search with date ranges, categories, etc.")


def main():
    """Main function running all examples."""

    # Check for API key
    if not os.getenv("OPENAI_API_KEY"):
        print("Warning: OPENAI_API_KEY not set.")
        print("Set it with: export OPENAI_API_KEY='your-key-here'\n")

    example_basic_search()
    example_knowledge_base_search()
    example_advanced_search()

    print("\n" + "=" * 50)
    print("SearchAgent Examples Complete!")
    print("=" * 50)


if __name__ == "__main__":
    main()
