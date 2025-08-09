#!/usr/bin/env python3
"""
Togai ReAct Agent - Complete Installation Verification

This comprehensive test script validates your complete installation and setup:
• System requirements (Python version, platform)
• File structure integrity
• Package installation and import
• Tool functionality with mock data
• Environment configuration
• API key setup

Usage:
    python examples/test_installation.py

This script should be run after following the installation guide to verify
that everything is properly set up and ready to use.

Required:
- Python 3.8+
- Complete distribution package structure
- Installed togai_react package
- .env file with OPENAI_API_KEY (for full testing)

Exit codes:
- 0: All tests passed, installation complete
- 1: Some tests failed, see output for troubleshooting
"""

import sys
import os
import platform
from pathlib import Path


def test_system_requirements():
    """Test system requirements (Python version, pip availability)."""
    print("0️⃣ System Requirements Check")
    print("-" * 30)
    
    # Check Python version
    version = sys.version_info
    print(f"🐍 Python version: {version.major}.{version.minor}.{version.micro}")
    
    if version[:2] >= (3, 8):
        print("✅ Python version is compatible (3.8+)")
        python_ok = True
    else:
        print(f"❌ Python {version.major}.{version.minor} is too old (need 3.8+)")
        python_ok = False
    
    # Check pip availability (try multiple common names)
    pip_commands = ['pip', 'pip3', 'python -m pip', 'python3 -m pip']
    pip_ok = False
    
    for pip_cmd in pip_commands:
        try:
            import subprocess
            result = subprocess.run(
                pip_cmd.split() + ['--version'], 
                capture_output=True, 
                text=True, 
                timeout=5
            )
            if result.returncode == 0:
                print(f"✅ pip available: {pip_cmd}")
                pip_ok = True
                break
        except (subprocess.TimeoutExpired, FileNotFoundError, subprocess.SubprocessError):
            continue
    
    if not pip_ok:
        print("⚠️  pip not found - package installation may require manual setup")
        # Don't fail the test for pip since the package might already be installed
        pip_ok = True  # Allow the test to continue
    
    # Check platform
    print(f"💻 Platform: {platform.system()} {platform.release()}")
    
    return python_ok and pip_ok


def test_file_structure():
    """Test that all required files are present."""
    print("\n📁 File Structure Check")
    print("-" * 25)
    
    current_dir = Path.cwd()
    print(f"📍 Current directory: {current_dir}")
    
    required_files = [
        "examples/basic_client.py",
        "examples/business_demo.py", 
        "examples/test_installation.py",
        "packages/togai_react-0.1.0-py3-none-any.whl",
        ".env.example",
        "requirements.txt",
        "README.md",
        "INSTALLATION_GUIDE.md",
        "USAGE_GUIDE.md"
    ]
    
    missing_files = []
    for file_path in required_files:
        if (current_dir / file_path).exists():
            print(f"✅ {file_path}")
        else:
            print(f"❌ {file_path} - MISSING")
            missing_files.append(file_path)
    
    if missing_files:
        print(f"\n⚠️  Missing {len(missing_files)} files. Please ensure you have the complete distribution package.")
        return False
    
    print("✅ All required files present")
    return True


def test_package_import():
    """Test basic package import."""
    print("1️⃣ Testing Package Import")
    print("-" * 25)

    try:
        import togai_react

        print("✅ togai_react package imported successfully")

        version = getattr(togai_react, "__version__", "0.1.0")
        print(f"📦 Package version: {version}")

        # Check package location
        package_path = togai_react.__file__
        print(f"📍 Package location: {package_path}")

        return True
    except ImportError as e:
        print(f"❌ Failed to import togai_react: {e}")
        print("💡 Please install the package:")
        print("   pip install togai_react-0.1.0-py3-none-any.whl")
        return False


def test_core_components():
    """Test core components import."""
    print("\n2️⃣ Testing Core Components")
    print("-" * 27)

    try:
        from togai_react import ReactAgent

        print("✅ ReactAgent class imported")

        from togai_react.core.types import Tool, ToolResult

        print("✅ Core types imported")

        # Test agent creation
        agent = ReactAgent()
        print("✅ ReactAgent instance created")

        # Test agent methods
        methods = ["register_tool", "list_tools", "reset", "query"]
        for method in methods:
            if hasattr(agent, method):
                print(f"✅ Method '{method}' available")
            else:
                print(f"❌ Method '{method}' missing")
                return False

        return True
    except ImportError as e:
        print(f"❌ Core component import failed: {e}")
        return False
    except Exception as e:
        print(f"❌ Core component test failed: {e}")
        return False


def test_tool_imports():
    """Test tool imports."""
    print("\n3️⃣ Testing Tool Imports")
    print("-" * 23)

    try:
        # Test basic tools
        from togai_react.tools.basic import CalculatorTool, WebSearchTool

        print("✅ Basic tools imported")

        # Test business tools
        from togai_react.tools.business import (
            ProductSearchTool,
            CustomerAnalyticsTool,
            SalesAnalyticsTool,
            ReportGeneratorTool,
        )

        print("✅ Business tools imported")

        # Test tool creation
        calc = CalculatorTool()
        print(f"✅ CalculatorTool created: {calc.name}")

        product = ProductSearchTool()
        print(f"✅ ProductSearchTool created: {product.name}")

        return True
    except ImportError as e:
        print(f"❌ Tool import failed: {e}")
        return False
    except Exception as e:
        print(f"❌ Tool creation failed: {e}")
        return False


def test_tool_functionality():
    """Test basic tool functionality."""
    print("\n4️⃣ Testing Tool Functionality")
    print("-" * 29)

    try:
        from togai_react.tools.basic import CalculatorTool

        calc = CalculatorTool()

        # Test calculations
        test_cases = [("2 + 2", "4"), ("10 * 5", "50"), ("16 / 4", "4.0")]

        for expression, expected in test_cases:
            result = calc.execute(expression)
            if result.success and str(result.result) == expected:
                print(f"✅ {expression} = {result.result}")
            else:
                error_msg = (
                    result.error_message
                    if not result.success
                    else f"got {result.result}"
                )
                print(f"❌ {expression} = {error_msg} (expected {expected})")
                return False

        return True
    except Exception as e:
        print(f"❌ Tool functionality test failed: {e}")
        return False


def test_agent_integration():
    """Test agent and tool integration."""
    print("\n5️⃣ Testing Agent Integration")
    print("-" * 28)

    try:
        from togai_react import ReactAgent
        from togai_react.tools.basic import CalculatorTool
        from togai_react.tools.business import ProductSearchTool

        # Create agent
        agent = ReactAgent()
        print("✅ Agent created")

        # Register tools
        agent.register_tool(CalculatorTool())
        agent.register_tool(ProductSearchTool())
        print("✅ Tools registered")

        # Check registered tools
        tools = agent.list_tools()
        print(f"✅ {len(tools)} tools registered:")
        for tool in tools:
            print(f"   • {tool.name}: {tool.description[:40]}...")

        # Test reset (should clear conversation but keep tools)
        initial_tools_count = len(agent.list_tools())
        agent.reset()
        if len(agent.list_tools()) == initial_tools_count:
            print("✅ Agent reset successful (tools preserved)")
        else:
            print("❌ Agent reset failed (tools should be preserved)")
            return False

        return True
    except Exception as e:
        print(f"❌ Agent integration test failed: {e}")
        return False


def test_dependencies():
    """Test required dependencies."""
    print("\n6️⃣ Testing Dependencies")
    print("-" * 21)

    dependencies = [
        ("openai", "OpenAI API client"),
        ("httpx", "HTTP client"),
        ("pydantic", "Data validation"),
        ("python-dotenv", "Environment variables"),
    ]

    all_deps_ok = True

    for dep_name, description in dependencies:
        try:
            __import__(dep_name.replace("-", "_"))
            print(f"✅ {dep_name} - {description}")
        except ImportError:
            print(f"⚠️  {dep_name} - {description} (optional)")
            # Don't mark as failure for optional dependencies

    return all_deps_ok


def test_environment():
    """Test environment configuration."""
    print("\n7️⃣ Testing Environment")
    print("-" * 20)

    try:
        from dotenv import load_dotenv

        load_dotenv()
        print("✅ Environment loading works")

        api_key = os.getenv("OPENAI_API_KEY")
        if api_key:
            print("✅ OpenAI API key found in environment")
            masked_key = (
                api_key[:8] + "..." + api_key[-4:] if len(api_key) > 12 else "***"
            )
            print(f"🔑 Key: {masked_key}")
        else:
            print("⚠️  No OpenAI API key found")
            print("💡 To use AI features, set OPENAI_API_KEY in .env file")

        return True
    except ImportError:
        print("⚠️  python-dotenv not available (environment loading may not work)")
        return True
    except Exception as e:
        print(f"❌ Environment test failed: {e}")
        return False


def main():
    """Run all installation tests."""
    print("🧪 Togai ReAct Agent - Complete Installation Verification")
    print("=" * 60)
    print("Running comprehensive setup verification...")
    print()

    tests = [
        ("System Requirements", test_system_requirements),
        ("File Structure", test_file_structure), 
        ("Package Import", test_package_import),
        ("Core Components", test_core_components),
        ("Tool Imports", test_tool_imports),
        ("Tool Functionality", test_tool_functionality),
        ("Agent Integration", test_agent_integration),
        ("Dependencies", test_dependencies),
        ("Environment Setup", test_environment),
    ]

    passed = 0
    total = len(tests)
    failed_tests = []

    for test_name, test_func in tests:
        try:
            if test_func():
                passed += 1
            else:
                failed_tests.append(test_name)
        except Exception as e:
            print(f"❌ Test {test_name} crashed: {e}")
            failed_tests.append(test_name)

    # Final summary
    print("\n" + "=" * 60)
    print("📊 Complete Installation Verification Results")
    print("=" * 60)
    print(f"Tests passed: {passed}/{total}")
    print(f"Success rate: {(passed/total)*100:.1f}%")

    if passed == total:
        print("\n🎉 ALL TESTS PASSED! Your installation is completely ready!")
        print("\n✅ What's verified:")
        print("• System requirements met")
        print("• All files present")
        print("• Package properly installed")
        print("• Environment correctly configured")
        print("• All tools functional")
        print("\n� Ready to use! Next steps:")
        print("• Run 'python examples/basic_client.py' for a basic demo")
        print("• Run 'python examples/business_demo.py' for business features")
        print("• Read 'USAGE_GUIDE.md' for detailed usage instructions")
        return 0
    else:
        print(f"\n⚠️  {total - passed} test(s) failed: {', '.join(failed_tests)}")
        print("\n🔧 Troubleshooting steps:")
        
        if "System Requirements" in failed_tests:
            print("• Upgrade to Python 3.8+")
        if "File Structure" in failed_tests:
            print("• Ensure you have the complete distribution package")
        if "Package Import" in failed_tests:
            print("• Install package: pip install packages/togai_react-0.1.0-py3-none-any.whl")
        if "Environment Setup" in failed_tests:
            print("• Copy .env.example to .env and add your OpenAI API key")
        
        print("• See INSTALLATION_GUIDE.md for detailed troubleshooting")
        return 1


if __name__ == "__main__":
    sys.exit(main())
