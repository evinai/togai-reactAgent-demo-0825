#!/usr/bin/env python3
"""
Test business intelligence tools.
"""

import unittest
import sys
import json
import tempfile
from pathlib import Path
from unittest.mock import Mock, patch

# Add the package to Python path for testing
sys.path.insert(
    0, str(Path(__file__).parent.parent / "togai-react-package-demo" / "src")
)

from togai_react.tools.business import (
    ProductSearchTool,
    CustomerAnalyticsTool,
    SalesAnalyticsTool,
)


class TestBusinessTools(unittest.TestCase):
    """Test business intelligence tools."""

    def setUp(self):
        # Create temporary data files for testing
        self.temp_dir = Path(tempfile.mkdtemp())

        # Sample product data
        self.products = [
            {
                "id": 1,
                "name": "Software A",
                "category": "Software",
                "revenue_ytd": 100000,
            },
            {
                "id": 2,
                "name": "Hardware B",
                "category": "Hardware",
                "revenue_ytd": 50000,
            },
        ]

        # Sample customer data
        self.customers = [
            {
                "id": 1,
                "name": "Tech Corp",
                "industry": "Technology",
                "lifetime_value": 200000,
                "satisfaction_score": 8.5,
            },
            {
                "id": 2,
                "name": "Finance Ltd",
                "industry": "Finance",
                "lifetime_value": 150000,
                "satisfaction_score": 7.0,
            },
        ]

        # Write test data files
        with open(self.temp_dir / "products.json", "w") as f:
            json.dump(self.products, f)

        with open(self.temp_dir / "customers.json", "w") as f:
            json.dump(self.customers, f)

    def test_product_search_tool(self):
        """Test product search functionality."""
        tool = ProductSearchTool(self.temp_dir / "products.json")

        # Test category search
        result = tool.execute("category=Software")
        self.assertTrue(result.success)
        self.assertEqual(result.result["count"], 1)
        self.assertEqual(result.result["products"][0]["name"], "Software A")

    def test_customer_analytics_tool(self):
        """Test customer analytics functionality."""
        tool = CustomerAnalyticsTool(self.temp_dir / "customers.json")

        # Test industry filter
        result = tool.execute("industry=Technology")
        self.assertTrue(result.success)
        self.assertEqual(result.result["count"], 1)
        self.assertEqual(result.result["customers"][0]["name"], "Tech Corp")

    def test_missing_data_files(self):
        """Test handling of missing data files."""
        tool = ProductSearchTool("/nonexistent/path/products.json")
        result = tool.execute("category=Software")
        self.assertFalse(result.success)
        self.assertIn("No product data available", result.error_message)


if __name__ == "__main__":
    unittest.main()
