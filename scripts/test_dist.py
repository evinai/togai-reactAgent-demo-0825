#!/usr/bin/env python3
"""
🧪 Distribution Package Tester
================================

Tests the built distribution packages (wheel and source dist) to ensure
they contain all necessary files and can be installed correctly.
"""

import os
import sys
import subprocess
import tempfile
import zipfile
import tarfile
from pathlib import Path


def print_header(title):
    """Print a formatted header."""
    print(f"\n{'='*60}")
    print(f"🧪 {title}")
    print(f"{'='*60}")


def print_step(step):
    """Print a step description."""
    print(f"\n📋 {step}")
    print("-" * 40)


def run_command(cmd, cwd=None, capture_output=True):
    """Run a command and return the result."""
    try:
        # Handle both string and list commands
        if isinstance(cmd, list):
            result = subprocess.run(
                cmd, cwd=cwd, capture_output=capture_output, text=True
            )
        else:
            result = subprocess.run(
                cmd, shell=True, cwd=cwd, capture_output=capture_output, text=True
            )
        return result.returncode == 0, result.stdout, result.stderr
    except Exception as e:
        return False, "", str(e)


def test_wheel_contents():
    """Test the contents of the wheel package."""
    print_step("Testing Wheel Package Contents")

    dist_dir = Path("togai-react-package-demo/dist")
    wheel_files = list(dist_dir.glob("*.whl"))

    if not wheel_files:
        print("❌ No wheel files found!")
        return False

    wheel_file = wheel_files[0]
    print(f"📦 Found wheel: {wheel_file.name}")

    # Extract and inspect wheel contents
    with zipfile.ZipFile(wheel_file, "r") as wheel:
        files = wheel.namelist()
        print(f"📁 Wheel contains {len(files)} files:")

        # Check for essential files
        essential_files = [
            "togai_react/__init__.py",
            "togai_react/core/agent.py",
            "togai_react/core/types.py",
            "togai_react/tools/basic.py",
            "togai_react/tools/business.py",
        ]

        missing_files = []
        for file in essential_files:
            if not any(f.endswith(file) for f in files):
                missing_files.append(file)

        if missing_files:
            print(f"❌ Missing essential files: {missing_files}")
            return False

        print("✅ All essential files found in wheel")

        # Show some key files
        for file in files[:10]:
            print(f"   📄 {file}")
        if len(files) > 10:
            print(f"   ... and {len(files) - 10} more files")

    return True


def test_sdist_contents():
    """Test the contents of the source distribution."""
    print_step("Testing Source Distribution Contents")

    dist_dir = Path("togai-react-package-demo/dist")
    sdist_files = list(dist_dir.glob("*.tar.gz"))

    if not sdist_files:
        print("❌ No source distribution files found!")
        return False

    sdist_file = sdist_files[0]
    print(f"📦 Found source dist: {sdist_file.name}")

    # Extract and inspect sdist contents
    with tarfile.open(sdist_file, "r:gz") as tar:
        files = tar.getnames()
        print(f"📁 Source dist contains {len(files)} files:")

        # Check for essential files
        essential_files = [
            "pyproject.toml",
            "src/togai_react/__init__.py",
            "src/togai_react/core/agent.py",
            "src/togai_react/tools/basic.py",
        ]

        missing_files = []
        for file in essential_files:
            if not any(f.endswith(file) for f in files):
                missing_files.append(file)

        if missing_files:
            print(f"❌ Missing essential files: {missing_files}")
            return False

        print("✅ All essential files found in source distribution")

        # Show some key files
        for file in files[:10]:
            print(f"   📄 {file}")
        if len(files) > 10:
            print(f"   ... and {len(files) - 10} more files")

    return True


def test_installation_in_venv():
    """Test installation in a clean virtual environment."""
    print_step("Testing Installation in Clean Environment")

    with tempfile.TemporaryDirectory() as temp_dir:
        venv_dir = Path(temp_dir) / "test_venv"

        # Create virtual environment
        print("🔧 Creating test virtual environment...")
        success, stdout, stderr = run_command(f"python -m venv {venv_dir}")
        if not success:
            print(f"❌ Failed to create venv: {stderr}")
            return False

        # Get paths for venv
        if sys.platform.startswith("win"):
            python_exe = venv_dir / "Scripts" / "python.exe"
            pip_exe = venv_dir / "Scripts" / "pip.exe"
        else:
            python_exe = venv_dir / "bin" / "python"
            pip_exe = venv_dir / "bin" / "pip"

        # Install wheel in venv
        dist_dir = Path("togai-react-package-demo/dist")
        wheel_files = list(dist_dir.glob("*.whl"))
        if not wheel_files:
            print("❌ No wheel file found for testing!")
            return False

        wheel_file = wheel_files[0].absolute()

        print(f"📦 Installing {wheel_file.name} in test environment...")
        # Note: Using pip in venv since uv has different venv handling
        success, stdout, stderr = run_command(f"{pip_exe} install {wheel_file}")
        if not success:
            print(f"❌ Installation failed: {stderr}")
            return False

        print("✅ Package installed successfully")

        # Test import
        print("🔍 Testing package import...")
        test_code = """
import sys
try:
    from togai_react import ReactAgent
    from togai_react.tools.basic import CalculatorTool
    from togai_react.tools.business import ProductSearchTool
    print("SUCCESS: All imports successful")
    print("LOCATION: " + str(sys.modules["togai_react"].__file__))
except ImportError as e:
    print("ERROR: Import failed - " + str(e))
    sys.exit(1)
"""

        success, stdout, stderr = run_command([str(python_exe), "-c", test_code])
        if not success:
            print(f"❌ Import test failed: {stderr}")
            return False

        if "SUCCESS" in stdout:
            print("✅ Import test passed")
            print(stdout.strip())
        else:
            print(f"❌ Import test failed: {stdout}")
            return False
        return True


def main():
    """Main test function."""
    print_header("Distribution Package Testing")

    # Check if dist directory exists
    dist_dir = Path("togai-react-package-demo/dist")
    if not dist_dir.exists():
        print("❌ Distribution directory not found!")
        print("💡 Run 'make build' first to create distribution packages")
        return 1

    # List available packages
    print_step("Available Distribution Packages")
    packages = list(dist_dir.glob("*"))
    if not packages:
        print("❌ No distribution packages found!")
        return 1

    for package in packages:
        size = package.stat().st_size / 1024  # KB
        print(f"📦 {package.name} ({size:.1f} KB)")

    # Run tests
    tests = [
        ("wheel contents", test_wheel_contents),
        ("source distribution contents", test_sdist_contents),
        ("installation in clean environment", test_installation_in_venv),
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
        print("\n🎉 All distribution tests passed!")
        return 0
    else:
        print(f"\n💥 {failed} test(s) failed!")
        return 1


if __name__ == "__main__":
    sys.exit(main())
