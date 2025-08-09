#!/usr/bin/env python3
"""
🚀 Basic Client Example - Togai ReAct Agent
============================================

This example demonstrates basic usage of the Togai ReAct Agent
with simple calculator functionality.

⚠️  INSTALLATION REQUIRED FIRST:
Before running this script, you must install the package:
    pip install packages/togai_react-0.1.0-py3-none-any.whl

Then verify installation:
    python examples/test_installation.py

Prerequisites:
- togai-react package installed (see above)
- Optional: OpenAI API key for full functionality
"""

import os
import sys
from dotenv import load_dotenv

# Check if package is installed
try:
    import togai_react

    print("✅ togai-react package found")
except ImportError:
    print("❌ ERROR: togai-react package not installed!")
    print(
        "📦 Please install first: pip install packages/togai_react-0.1.0-py3-none-any.whl"
    )
    print("🔧 Then verify: python examples/test_installation.py")
    sys.exit(1)

# Load environment variables
load_dotenv()


def test_basic_functionality():
    """Test basic agent functionality without OpenAI."""
    print("🧪 Testing Basic Functionality (No OpenAI Required)")
    print("=" * 50)

    try:
        from togai_react import ReactAgent
        from togai_react.tools.basic import CalculatorTool

        # Create agent without OpenAI client
        agent = ReactAgent()

        # Register calculator tool
        agent.register_tool(CalculatorTool())

        print(f"✅ Agent created successfully")
        print(f"✅ Tools registered: {len(agent.list_tools())}")

        # Test calculator directly
        calc_tool = CalculatorTool()
        test_calculations = ["2 + 2", "10 * 5", "100 / 4", "sqrt(16)", "2 ** 3"]

        print("\n🧮 Calculator Tests:")
        for calc in test_calculations:
            result = calc_tool.execute(calc)
            if result.success:
                print(f"  {calc} = {result.result}")
            else:
                print(f"  {calc} = Error: {result.error_message}")

        print("\n🎉 Basic functionality test completed successfully!")
        return True

    except ImportError as e:
        print(f"❌ Import error: {e}")
        print("Please ensure the togai-react package is installed:")
        print("pip install togai_react-0.1.0-py3-none-any.whl")
        return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False


def test_with_openai():
    """Test with OpenAI integration."""
    print("\n🤖 Testing with OpenAI Integration")
    print("=" * 40)

    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("⚠️  No OpenAI API key found in environment")
        print("To test with OpenAI:")
        print("1. Get API key from https://platform.openai.com/api-keys")
        print("2. Set OPENAI_API_KEY in your .env file")
        print("3. Re-run this script")
        return False

    try:
        from openai import OpenAI
        from togai_react import ReactAgent
        from togai_react.tools.basic import CalculatorTool

        # Create OpenAI client
        client = OpenAI()

        # Create agent with OpenAI
        agent = ReactAgent(client)
        agent.register_tool(CalculatorTool())

        print("✅ Agent created with OpenAI client")
        print("✅ Calculator tool registered")

        # Test query (this would use OpenAI API)
        print("\n🧠 Testing AI Query:")
        print("Query: 'What is 15% of 200?'")
        print("Note: This would use OpenAI API credits")

        # Uncomment the next line to actually call OpenAI
        # result = agent.query("What is 15% of 200?")
        # print(f"Result: {result}")

        print("✅ OpenAI integration setup successful!")
        return True

    except ImportError:
        print("❌ OpenAI package not found")
        print("Install with: pip install openai")
        return False
    except Exception as e:
        print(f"❌ OpenAI setup error: {e}")
        return False


def main():
    """Main demonstration function."""
    print("🚀 Togai ReAct Agent - Basic Client Demo")
    print("=" * 45)
    print("This demo shows basic usage of the Togai ReAct Agent")
    print()

    # Test basic functionality
    basic_success = test_basic_functionality()

    if basic_success:
        # Test OpenAI integration
        test_with_openai()

    print("\n" + "=" * 45)
    print("📚 Next Steps:")
    print("1. Try the business intelligence demo: python business_demo.py")
    print("2. Read the usage guide: USAGE_GUIDE.md")
    print("3. Create your own custom tools")
    print("4. Integrate with your applications")

    if basic_success:
        print("\n🎉 Demo completed successfully!")
        return 0
    else:
        print("\n❌ Demo failed - please check installation")
        return 1


if __name__ == "__main__":
    sys.exit(main())
