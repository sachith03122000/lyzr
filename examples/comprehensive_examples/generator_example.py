"""
Comprehensive Generator Example

This example demonstrates how to use Lyzr's Generator for content generation tasks.
"""

import os
from lyzr import Generator


def example_basic_generation():
    """Demonstrate basic text generation."""
    print("=" * 50)
    print("Example 1: Basic Text Generation")
    print("=" * 50)

    prompt = "Write a short introduction to machine learning"

    print(f"\nPrompt: {prompt}")
    print("\nNote: Initialize Generator and call generation method")
    print("Example: result = Generator.generate(prompt=prompt)")


def example_report_generation():
    """Demonstrate report generation."""
    print("\n" + "=" * 50)
    print("Example 2: Report Generation")
    print("=" * 50)

    print("\nGenerating structured reports...")
    print("Example: Generate business reports, technical documentation, etc.")


def example_creative_generation():
    """Demonstrate creative content generation."""
    print("\n" + "=" * 50)
    print("Example 3: Creative Content Generation")
    print("=" * 50)

    print("\nGenerating creative content:")
    print("- Story writing")
    print("- Marketing copy")
    print("- Social media posts")


def example_custom_generation():
    """Demonstrate generation with custom parameters."""
    print("\n" + "=" * 50)
    print("Example 4: Custom Generation Parameters")
    print("=" * 50)

    print("\nUsing custom parameters:")
    print("- Temperature control for creativity")
    print("- Max tokens for length control")
    print("- System prompts for behavior customization")


def main():
    """Main function running all examples."""

    # Check for API key
    if not os.getenv("OPENAI_API_KEY"):
        print("Warning: OPENAI_API_KEY not set.")
        print("Set it with: export OPENAI_API_KEY='your-key-here'\n")

    example_basic_generation()
    example_report_generation()
    example_creative_generation()
    example_custom_generation()

    print("\n" + "=" * 50)
    print("Generator Examples Complete!")
    print("=" * 50)


if __name__ == "__main__":
    main()
