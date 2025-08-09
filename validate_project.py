#!/usr/bin/env python3
"""
🎉 Final validation script to demonstrate the complete Togai ReAct Agent project.
This script validates all major components and functionality.
"""

import sys
import json
from pathlib import Path


def validate_project_structure():
    """Validate that all required project files exist."""
    print("📁 Validating Project Structure...")

    required_files = [
        "README.md",
        "INSTALLATION.md",
        "ROADMAP.md",
        "PROJECT_SUMMARY.md",
        "data/products.json",
        "data/customers.json",
        "data/sales.json",
        "docs/use-cases.md",
        "docs/best-practices.md",
        "docs/architecture-patterns.md",
        "examples/basic_usage.py",
        "examples/business_intelligence.py",
        "notebooks/react_agent_v2_demo.ipynb",
        "notebooks/data_analysis_demo.ipynb",
        "tests/test_suite.py",
        "togai-react-package-demo/pyproject.toml",
        "togai-react-package-demo/src/togai_react/__init__.py",
    ]

    missing_files = []
    for file_path in required_files:
        if not Path(file_path).exists():
            missing_files.append(file_path)

    if missing_files:
        print(f"❌ Missing files: {missing_files}")
        return False

    print("✅ All required files present")
    return True


def validate_data_files():
    """Validate that data files contain valid JSON."""
    print("\n📊 Validating Data Files...")

    data_files = ["data/products.json", "data/customers.json", "data/sales.json"]

    for file_path in data_files:
        try:
            with open(file_path, "r") as f:
                data = json.load(f)
                print(f"✅ {file_path}: {len(data)} records")
        except Exception as e:
            print(f"❌ {file_path}: {e}")
            return False

    return True


def validate_package_structure():
    """Validate the installable package structure."""
    print("\n📦 Validating Package Structure...")

    package_files = [
        "togai-react-package-demo/src/togai_react/__init__.py",
        "togai-react-package-demo/src/togai_react/core/__init__.py",
        "togai-react-package-demo/src/togai_react/core/agent.py",
        "togai-react-package-demo/src/togai_react/core/types.py",
        "togai-react-package-demo/src/togai_react/tools/__init__.py",
        "togai-react-package-demo/src/togai_react/tools/basic.py",
        "togai-react-package-demo/src/togai_react/tools/business.py",
    ]

    for file_path in package_files:
        if not Path(file_path).exists():
            print(f"❌ Missing: {file_path}")
            return False

    print("✅ Package structure complete")
    return True


def run_tests():
    """Run the test suite."""
    print("\n🧪 Running Test Suite...")

    import subprocess

    try:
        result = subprocess.run(
            [sys.executable, "tests/test_suite.py"],
            capture_output=True,
            text=True,
            timeout=30,
        )

        if result.returncode == 0:
            print("✅ All tests passed")
            return True
        else:
            print(f"❌ Tests failed: {result.stderr}")
            return False
    except Exception as e:
        print(f"❌ Test execution error: {e}")
        return False


def validate_imports():
    """Test that the package can be imported."""
    print("\n🔧 Validating Package Imports...")

    # Add package to path
    package_path = Path("togai-react-package-demo/src")
    sys.path.insert(0, str(package_path))

    try:
        # Test core imports
        from togai_react.core.types import ToolResult, Tool
        from togai_react.core.agent import ReactAgent
        from togai_react.tools.basic import CalculatorTool
        from togai_react.tools.business import ProductSearchTool

        print("✅ Core imports successful")

        # Test basic functionality
        calc = CalculatorTool()
        result = calc.execute("2 + 3")
        if result.success and result.result == 5:
            print("✅ Basic tool execution works")
        else:
            print("❌ Tool execution failed")
            return False

        return True

    except Exception as e:
        print(f"❌ Import error: {e}")
        return False


def main():
    """Run all validation checks."""
    print("🎯 Togai ReAct Agent Project Validation")
    print("=" * 50)

    checks = [
        ("Project Structure", validate_project_structure),
        ("Data Files", validate_data_files),
        ("Package Structure", validate_package_structure),
        ("Package Imports", validate_imports),
        ("Test Suite", run_tests),
    ]

    passed = 0
    total = len(checks)

    for check_name, check_func in checks:
        try:
            if check_func():
                passed += 1
            else:
                print(f"\n⚠️  {check_name} validation failed")
        except Exception as e:
            print(f"\n💥 {check_name} validation error: {e}")

    print("\n" + "=" * 50)
    print(f"🎯 Validation Results: {passed}/{total} checks passed")

    if passed == total:
        print("\n🎉 SUCCESS: All validations passed!")
        print("✨ The Togai ReAct Agent project is complete and functional!")
        print("\n🚀 Ready for:")
        print("  • Educational demonstrations")
        print("  • Business intelligence applications")
        print("  • Extension and customization")
        print("  • Production deployment")
    else:
        print(f"\n⚠️  WARNING: {total - passed} validation(s) failed")
        print("Please review the errors above and fix any issues.")

    return passed == total


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
