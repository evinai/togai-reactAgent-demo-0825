#!/usr/bin/env python3
"""
Test configuration and utility functions.
"""

import unittest
from togai_react.core.types import ToolResult


class TestToolResult(unittest.TestCase):
    """Test the ToolResult data class."""

    def test_successful_result(self):
        """Test creating a successful result."""
        result = ToolResult(success=True, result="test value")
        self.assertTrue(result.success)
        self.assertEqual(result.result, "test value")
        self.assertIsNone(result.error_message)

    def test_error_result(self):
        """Test creating an error result."""
        result = ToolResult(success=False, error_message="test error")
        self.assertFalse(result.success)
        self.assertEqual(result.error_message, "test error")
        self.assertIsNone(result.result)

    def test_string_representation(self):
        """Test string representation of results."""
        success_result = ToolResult(success=True, result="success")
        self.assertIn("success", str(success_result))

        error_result = ToolResult(success=False, error_message="error")
        self.assertIn("error", str(error_result))


if __name__ == "__main__":
    unittest.main()
