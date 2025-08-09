#!/usr/bin/env python3
"""
Test Runner for Togai React Package
Runs all tests in the tests directory with UV compatibility
"""

import sys
import os
import subprocess
import unittest
from pathlib import Path


def discover_and_run_tests():
    """Discover and run all tests in the tests directory"""

    # Get the tests directory
    tests_dir = Path(__file__).parent
    project_root = tests_dir.parent

    # Add project root to Python path
    sys.path.insert(0, str(project_root))

    print("🧪 TOGAI REACT PACKAGE - TEST RUNNER")
    print("=" * 50)
    print(f"📁 Tests Directory: {tests_dir}")
    print(f"📁 Project Root: {project_root}")
    print()

    # Discover tests
    loader = unittest.TestLoader()

    # Change to tests directory for discovery
    original_cwd = os.getcwd()
    os.chdir(tests_dir)

    try:
        # Discover tests starting from current directory
        suite = loader.discover(".", pattern="test_*.py")

        # Count tests
        test_count = suite.countTestCases()
        print(f"🔍 Discovered {test_count} test cases")
        print()

        # Run tests
        runner = unittest.TextTestRunner(verbosity=2, descriptions=True, failfast=False)

        result = runner.run(suite)

        # Print summary
        print()
        print("=" * 50)
        print("📊 TEST SUMMARY")
        print("=" * 50)
        print(f"✅ Tests Run: {result.testsRun}")
        print(f"❌ Failures: {len(result.failures)}")
        print(f"⚠️  Errors: {len(result.errors)}")
        print(f"⏭️  Skipped: {len(result.skipped) if hasattr(result, 'skipped') else 0}")

        if result.wasSuccessful():
            print("🎉 ALL TESTS PASSED!")
            return 0
        else:
            print("❌ SOME TESTS FAILED!")

            if result.failures:
                print("\n📋 FAILURES:")
                for test, traceback in result.failures:
                    print(f"  • {test}")

            if result.errors:
                print("\n📋 ERRORS:")
                for test, traceback in result.errors:
                    print(f"  • {test}")

            return 1

    except Exception as e:
        print(f"❌ Error running tests: {e}")
        return 1
    finally:
        # Restore original working directory
        os.chdir(original_cwd)


def run_with_uv():
    """Run tests using UV if available"""

    # Check if we're in a UV environment
    if "VIRTUAL_ENV" in os.environ or "UV_PROJECT_ENVIRONMENT" in os.environ:
        print("🚀 Running tests in UV environment")
        return discover_and_run_tests()

    # Try to run with UV
    try:
        print("🚀 Attempting to run tests with UV...")
        project_root = Path(__file__).parent.parent

        result = subprocess.run(
            ["uv", "run", "python", "tests/run_tests.py"],
            cwd=project_root,
            capture_output=False,
        )

        return result.returncode

    except FileNotFoundError:
        print("⚠️  UV not found, running tests directly")
        return discover_and_run_tests()
    except Exception as e:
        print(f"⚠️  UV execution failed: {e}")
        print("Running tests directly...")
        return discover_and_run_tests()


if __name__ == "__main__":
    # If called directly, run with UV support
    if len(sys.argv) > 1 and sys.argv[1] == "--direct":
        # Direct mode for recursive calls
        sys.exit(discover_and_run_tests())
    else:
        # Try UV first, fallback to direct
        sys.exit(run_with_uv())
