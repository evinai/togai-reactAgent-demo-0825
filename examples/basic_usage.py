#!/usr/bin/env python3
"""
Example usage script for the Togai ReAct Agent package.
Demonstrates basic agent setup and tool usage.
"""

import os
import sys
from pathlib import Path

# Add the package to Python path for development
sys.path.insert(
    0, str(Path(__file__).parent.parent / "togai-react-package-demo" / "src")
)

from dotenv import load_dotenv
from openai import OpenAI

# Try importing from installed package first, then from local source
try:
    from togai_react import ReactAgent, CalculatorTool, WebSearchTool

    print("✅ Using installed togai_react package")
except ImportError:
    print("📦 Package not installed, using local source code")
    from togai_react.core.agent import ReactAgent
    from togai_react.tools.basic import CalculatorTool, WebSearchTool


def main():
    """Demonstrate basic ReAct agent usage."""

    # Load environment variables
    load_dotenv()

    # Initialize OpenAI client
    client = OpenAI()

    # Create the agent
    agent = ReactAgent(client, model="gpt-4o-mini", temperature=0)

    # Register tools
    agent.register_tool(CalculatorTool())
    agent.register_tool(WebSearchTool())

    print("🤖 Togai ReAct Agent Demo")
    print("=" * 40)

    # List available tools
    print("\n📋 Available Tools:")
    agent.list_tools()

    # Example queries
    examples = [
        "Calculate the compound interest on $10,000 at 5% annual rate for 3 years",
        "What's the square root of 144 plus 25% of 200?",
        "Search for the latest news about artificial intelligence",
    ]

    print("\n🎯 Example Queries:")
    for i, example in enumerate(examples, 1):
        print(f"\n{i}. {example}")
        try:
            result = agent.query(example, verbose=True, max_turns=5)
            print(f"   💡 Result: {result}")
        except Exception as e:
            print(f"   ❌ Error: {e}")
        print("-" * 50)

    # Interactive mode
    print("\n🎮 Interactive Mode (type 'quit' to exit):")
    while True:
        try:
            query = input("\n🤔 Your question: ").strip()
            if query.lower() in ["quit", "exit", "q"]:
                break
            if query:
                result = agent.query(query, verbose=True)
                print(f"💡 Answer: {result}")
        except KeyboardInterrupt:
            break
        except Exception as e:
            print(f"❌ Error: {e}")

    print("\n👋 Thanks for using Togai ReAct Agent!")


if __name__ == "__main__":
    main()
