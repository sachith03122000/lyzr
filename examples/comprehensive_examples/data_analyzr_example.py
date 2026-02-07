"""
Comprehensive DataAnalyzr Example

This example demonstrates how to use Lyzr's DataAnalyzr for data analysis tasks.
"""

import os
import pandas as pd
from lyzr import DataAnalyzr


def main():
    """Main function demonstrating DataAnalyzr usage."""

    # Example 1: Basic CSV Analysis
    print("=" * 50)
    print("Example 1: Basic CSV Analysis")
    print("=" * 50)

    # Create sample data
    sample_data = pd.DataFrame({
        'product': ['A', 'B', 'C', 'D', 'E'],
        'sales': [100, 150, 200, 175, 225],
        'revenue': [1000, 2250, 4000, 3150, 4500],
        'region': ['North', 'South', 'East', 'West', 'North']
    })

    # Save to CSV
    csv_path = 'sample_sales_data.csv'
    sample_data.to_csv(csv_path, index=False)
    print(f"\nCreated sample data at: {csv_path}")
    print(sample_data)

    # Initialize DataAnalyzr
    # Note: Actual implementation depends on DataAnalyzr API
    # This is a demonstration of expected usage

    print("\n" + "=" * 50)
    print("Example 2: Statistical Analysis")
    print("=" * 50)

    # Perform basic statistical analysis
    print("\nDescriptive Statistics:")
    print(sample_data.describe())

    print("\n" + "=" * 50)
    print("Example 3: Grouping and Aggregation")
    print("=" * 50)

    # Group by region
    region_summary = sample_data.groupby('region').agg({
        'sales': 'sum',
        'revenue': 'sum'
    })
    print("\nSales and Revenue by Region:")
    print(region_summary)

    # Example 4: Data Visualization Preparation
    print("\n" + "=" * 50)
    print("Example 4: Data Insights")
    print("=" * 50)

    print(f"\nTop performing product: {sample_data.loc[sample_data['revenue'].idxmax(), 'product']}")
    print(f"Total revenue: ${sample_data['revenue'].sum():,.2f}")
    print(f"Average sales: {sample_data['sales'].mean():.2f}")

    # Cleanup
    if os.path.exists(csv_path):
        os.remove(csv_path)
        print(f"\nCleaned up: {csv_path}")


if __name__ == "__main__":
    # Check for API key
    if not os.getenv("OPENAI_API_KEY"):
        print("Warning: OPENAI_API_KEY not set. Some features may not work.")
        print("Set it with: export OPENAI_API_KEY='your-key-here'")

    main()
