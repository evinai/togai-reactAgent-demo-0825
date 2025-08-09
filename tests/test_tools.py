#!/usr/bin/env python3
"""
Test basic tools functionality.
"""

import unittest
import sys
from pathlib import Path
from unittest.mock import Mock, patch

# Add the package to Python path for testing
sys.path.insert(
    0, str(Path(__file__).parent.parent / "togai-react-package-demo" / "src")
)

from togai_react.core.types import ToolResult
from togai_react.tools.basic import CalculatorTool


class TestCalculatorTool(unittest.TestCase):
    """Test the calculator tool functionality."""

    def setUp(self):
        self.calculator = CalculatorTool()

    def test_basic_arithmetic(self):
        """Test basic arithmetic operations."""
        result = self.calculator.execute("2 + 3")
        self.assertTrue(result.success)
        self.assertEqual(result.result, 5)

        result = self.calculator.execute("10 * 5")
        self.assertTrue(result.success)
        self.assertEqual(result.result, 50)

    def test_complex_calculation(self):
        """Test more complex calculations."""
        result = self.calculator.execute("(100 + 50) * 0.1")
        self.assertTrue(result.success)
        self.assertEqual(result.result, 15.0)

    def test_math_functions(self):
        """Test mathematical functions."""
        result = self.calculator.execute("sqrt(16)")
        self.assertTrue(result.success)
        self.assertEqual(result.result, 4.0)

    def test_invalid_expression(self):
        """Test handling of invalid expressions."""
        result = self.calculator.execute("invalid expression")
        self.assertFalse(result.success)
        self.assertIsNotNone(result.error_message)

    def test_unsafe_operations(self):
        """Test that unsafe operations are blocked."""
        # Should not be able to import modules
        result = self.calculator.execute("__import__('os').system('ls')")
        self.assertFalse(result.success)


if __name__ == "__main__":
    unittest.main()
