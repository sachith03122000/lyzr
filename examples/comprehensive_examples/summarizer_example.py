"""
Comprehensive Summarizer Example

This example demonstrates how to use Lyzr's Summarizer for text summarization tasks.
"""

import os
from lyzr import Summarizer


def example_basic_summarization():
    """Demonstrate basic text summarization."""
    print("=" * 50)
    print("Example 1: Basic Text Summarization")
    print("=" * 50)

    sample_text = """
    Artificial intelligence (AI) is intelligence demonstrated by machines, in contrast to the
    natural intelligence displayed by humans and animals. Leading AI textbooks define the field
    as the study of "intelligent agents": any device that perceives its environment and takes
    actions that maximize its chance of successfully achieving its goals. Colloquially, the
    term "artificial intelligence" is often used to describe machines (or computers) that mimic
    "cognitive" functions that humans associate with the human mind, such as "learning" and
    "problem solving".
    """

    print("\nOriginal Text:")
    print(sample_text)
    print("\nNote: Initialize Summarizer and call summarization method")
    print("Example: summary = Summarizer.summarize(text=sample_text)")


def example_document_summarization():
    """Demonstrate document summarization."""
    print("\n" + "=" * 50)
    print("Example 2: Document Summarization")
    print("=" * 50)

    print("\nSummarizing PDF or text documents...")
    print("Example: summary = Summarizer.pdf_summarize(input_files=['document.pdf'])")


def example_multi_document_summarization():
    """Demonstrate multi-document summarization."""
    print("\n" + "=" * 50)
    print("Example 3: Multi-Document Summarization")
    print("=" * 50)

    print("\nSummarizing multiple documents into a single summary...")
    print("Example: Combine summaries from multiple sources")


def example_custom_summarization():
    """Demonstrate summarization with custom parameters."""
    print("\n" + "=" * 50)
    print("Example 4: Custom Summarization Parameters")
    print("=" * 50)

    print("\nUsing custom parameters:")
    print("- Summary length control")
    print("- Focus on specific topics")
    print("- Different summarization styles (extractive vs abstractive)")


def main():
    """Main function running all examples."""

    # Check for API key
    if not os.getenv("OPENAI_API_KEY"):
        print("Warning: OPENAI_API_KEY not set.")
        print("Set it with: export OPENAI_API_KEY='your-key-here'\n")

    example_basic_summarization()
    example_document_summarization()
    example_multi_document_summarization()
    example_custom_summarization()

    print("\n" + "=" * 50)
    print("Summarizer Examples Complete!")
    print("=" * 50)


if __name__ == "__main__":
    main()
