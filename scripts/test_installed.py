#!/usr/bin/env python3
"""
🔍 Installed Package Tester
============================

Tests the currently installed togai-react package to ensure it works
correctly after installation from distribution packages.
"""

import sys
import importlib
import inspect
from pathlib import Path


def print_header(title):
    """Print a formatted header."""
    print(f"\n{'='*60}")
    print(f"🔍 {title}")
    print(f"{'='*60}")


def print_step(step):
    """Print a step description."""
    print(f"\n📋 {step}")
    print("-" * 40)


def test_package_import():
    """Test basic package import."""
    print_step("Testing Package Import")

    try:
        import togai_react

        print("✅ togai_react package imported successfully")
        print(f"📍 Package location: {togai_react.__file__}")

        # Check version if available
        if hasattr(togai_react, "__version__"):
            print(f"📝 Version: {togai_react.__version__}")

        return True
    except ImportError as e:
        print(f"❌ Failed to import togai_react: {e}")
        return False


def test_core_imports():
    """Test core module imports."""
    print_step("Testing Core Module Imports")

    try:
        from togai_react import ReactAgent

        print("✅ ReactAgent imported successfully")

        from togai_react.core.types import ToolResult, Tool

        print("✅ Core types imported successfully")

        return True
    except ImportError as e:
        print(f"❌ Failed to import core modules: {e}")
        return False


def test_tool_imports():
    """Test tool module imports."""
    print_step("Testing Tool Module Imports")

    try:
        from togai_react.tools.basic import CalculatorTool, WebSearchTool

        print("✅ Basic tools imported successfully")

        from togai_react.tools.business import (
            ProductSearchTool,
            CustomerAnalyticsTool,
            SalesAnalyticsTool,
            ReportGeneratorTool,
        )

        print("✅ Business tools imported successfully")

        return True
    except ImportError as e:
        print(f"❌ Failed to import tool modules: {e}")
        return False


def test_agent_creation():
    """Test agent creation without OpenAI client."""
    print_step("Testing Agent Creation")

    try:
        from togai_react import ReactAgent

        # Test creating agent without client (should work for basic functionality)
        agent = ReactAgent()
        print("✅ ReactAgent created successfully")

        # Test method availability
        methods = ["register_tool", "list_tools", "reset"]
        for method in methods:
            if hasattr(agent, method):
                print(f"✅ Method '{method}' available")
            else:
                print(f"❌ Method '{method}' missing")
                return False

        return True
    except Exception as e:
        print(f"❌ Failed to create ReactAgent: {e}")
        return False


def test_tool_creation():
    """Test tool creation and basic functionality."""
    print_step("Testing Tool Creation")

    try:
        from togai_react.tools.basic import CalculatorTool
        from togai_react.tools.business import ProductSearchTool

        # Test basic tool creation
        calc_tool = CalculatorTool()
        print("✅ CalculatorTool created successfully")
        print(f"📝 Tool name: {calc_tool.name}")
        print(f"📄 Tool description: {calc_tool.description[:50]}...")

        # Test business tool creation
        product_tool = ProductSearchTool()
        print("✅ ProductSearchTool created successfully")
        print(f"📝 Tool name: {product_tool.name}")
        print(f"📄 Tool description: {product_tool.description[:50]}...")

        return True
    except Exception as e:
        print(f"❌ Failed to create tools: {e}")
        return False


def test_tool_registration():
    """Test tool registration with agent."""
    print_step("Testing Tool Registration")

    try:
        from togai_react import ReactAgent
        from togai_react.tools.basic import CalculatorTool
        from togai_react.tools.business import ProductSearchTool

        agent = ReactAgent()
        calc_tool = CalculatorTool()
        product_tool = ProductSearchTool()

        # Register tools
        agent.register_tool(calc_tool)
        agent.register_tool(product_tool)
        print("✅ Tools registered successfully")

        # List tools
        tools = agent.list_tools()
        print(f"📋 Registered tools: {len(tools)}")
        for tool in tools:
            print(f"   🔧 {tool.name}")

        if len(tools) != 2:
            print(f"❌ Expected 2 tools, got {len(tools)}")
            return False

        return True
    except Exception as e:
        print(f"❌ Failed to register tools: {e}")
        return False


def test_package_structure():
    """Test package structure and file organization."""
    print_step("Testing Package Structure")

    try:
        import togai_react

        package_path = Path(togai_react.__file__).parent
        print(f"📁 Package path: {package_path}")

        # Check expected structure
        expected_files = [
            "__init__.py",
            "core/__init__.py",
            "core/agent.py",
            "core/types.py",
            "tools/__init__.py",
            "tools/basic.py",
            "tools/business.py",
        ]

        missing_files = []
        for file in expected_files:
            file_path = package_path / file
            if file_path.exists():
                print(f"✅ {file}")
            else:
                print(f"❌ {file} - MISSING")
                missing_files.append(file)

        if missing_files:
            print(f"❌ Missing files: {missing_files}")
            return False

        return True
    except Exception as e:
        print(f"❌ Failed to check package structure: {e}")
        return False


def test_tool_execution():
    """Test basic tool execution (without OpenAI)."""
    print_step("Testing Tool Execution")

    try:
        from togai_react.tools.basic import CalculatorTool

        calc_tool = CalculatorTool()

        # Test simple calculation
        result = calc_tool.execute("2 + 2")
        print(f"✅ Calculator test: 2 + 2 = {result.result}")

        if "4" not in str(result.result):
            print(f"❌ Unexpected result: {result.result}")
            return False

        return True
    except Exception as e:
        print(f"❌ Failed to execute tool: {e}")
        return False


def test_module_metadata():
    """Test module metadata and introspection."""
    print_step("Testing Module Metadata")

    try:
        import togai_react
        from togai_react import ReactAgent
        from togai_react.tools.basic import CalculatorTool

        # Check docstrings
        if ReactAgent.__doc__:
            print("✅ ReactAgent has docstring")
        else:
            print("⚠️  ReactAgent missing docstring")

        if CalculatorTool.__doc__:
            print("✅ CalculatorTool has docstring")
        else:
            print("⚠️  CalculatorTool missing docstring")

        # Check methods
        agent_methods = [m for m in dir(ReactAgent) if not m.startswith("_")]
        print(f"📋 ReactAgent public methods: {len(agent_methods)}")
        for method in agent_methods[:5]:  # Show first 5
            print(f"   🔧 {method}")

        return True
    except Exception as e:
        print(f"❌ Failed to check metadata: {e}")
        return False


def main():
    """Main test function."""
    print_header("Installed Package Testing")

    # Run tests
    tests = [
        ("package import", test_package_import),
        ("core imports", test_core_imports),
        ("tool imports", test_tool_imports),
        ("agent creation", test_agent_creation),
        ("tool creation", test_tool_creation),
        ("tool registration", test_tool_registration),
        ("package structure", test_package_structure),
        ("tool execution", test_tool_execution),
        ("module metadata", test_module_metadata),
    ]

    passed = 0
    failed = 0

    for test_name, test_func in tests:
        try:
            if test_func():
                print(f"✅ {test_name.title()} - PASSED")
                passed += 1
            else:
                print(f"❌ {test_name.title()} - FAILED")
                failed += 1
        except Exception as e:
            print(f"❌ {test_name.title()} - ERROR: {e}")
            failed += 1

    # Summary
    print_header("Test Results Summary")
    print(f"✅ Passed: {passed}")
    print(f"❌ Failed: {failed}")
    print(f"📊 Total: {passed + failed}")

    if failed == 0:
        print("\n🎉 All installed package tests passed!")
        print("📦 The package is working correctly after installation!")
        return 0
    else:
        print(f"\n💥 {failed} test(s) failed!")
        print("🔧 The installed package may have issues.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
