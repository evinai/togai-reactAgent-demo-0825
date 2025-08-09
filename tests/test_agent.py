#!/usr/bin/env python3
"""
Test core agent functionality.
"""

import unittest
import sys
from pathlib import Path
from unittest.mock import Mock

# Add the package to Python path for testing
sys.path.insert(
    0, str(Path(__file__).parent.parent / "togai-react-package-demo" / "src")
)

from togai_react.core.agent import ReactAgent
from togai_react.tools.basic import CalculatorTool


class TestReactAgent(unittest.TestCase):
    """Test the ReAct agent functionality."""

    def setUp(self):
        # Mock OpenAI client for testing
        self.mock_client = Mock()
        self.agent = ReactAgent(self.mock_client, model="gpt-4o-mini")
        self.agent.register_tool(CalculatorTool())

    def test_tool_registration(self):
        """Test tool registration."""
        self.assertEqual(len(self.agent.tools), 1)
        self.assertIn("calculate", self.agent.tools)

    def test_tool_description_generation(self):
        """Test tool description for prompt."""
        prompt = self.agent._build_system_prompt()
        self.assertIn("calculate", prompt)
        self.assertIn("mathematical calculations", prompt.lower())

    def test_agent_initialization(self):
        """Test agent initialization."""
        self.assertEqual(self.agent.model, "gpt-4o-mini")
        self.assertEqual(self.agent.temperature, 0)
        self.assertIsInstance(self.agent.tools, dict)
        self.assertIsInstance(self.agent.conversation_history, list)

    def test_query_method_exists(self):
        """Test that query method exists and is callable."""
        self.assertTrue(hasattr(self.agent, "query"))
        self.assertTrue(callable(getattr(self.agent, "query")))


if __name__ == "__main__":
    unittest.main()
