#!/usr/bin/env python3
"""
Main test runner that discovers and runs all tests.
This replaces the previous monolithic test suite with modular test discovery.
"""

import unittest
import sys
from pathlib import Path

# Add the package to Python path for testing
sys.path.insert(0, str(Path(__file__).parent.parent / "togai-react-package-demo" / "src"))


def run_all_tests():
    """Discover and run all tests in the tests directory."""
    
    print("🧪 Togai ReAct Agent Test Suite")
    print("=" * 40)
    
    # Discover all tests in the current directory
    loader = unittest.TestLoader()
    test_dir = Path(__file__).parent
    suite = loader.discover(test_dir, pattern='test_*.py')
    
    # Run tests with detailed output
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Summary
    print("\n" + "=" * 40)
    print(f"🧪 Tests run: {result.testsRun}")
    print(f"✅ Passed: {result.testsRun - len(result.failures) - len(result.errors)}")
    print(f"❌ Failed: {len(result.failures)}")
    print(f"💥 Errors: {len(result.errors)}")
    print(f"⏭️  Skipped: {len(result.skipped)}")
    
    if result.failures:
        print("\n❌ Failures:")
        for test, traceback in result.failures:
            print(f"  - {test}: {traceback.split('AssertionError:')[-1].strip()}")
    
    if result.errors:
        print("\n💥 Errors:")
        for test, traceback in result.errors:
            print(f"  - {test}: {traceback.split('Exception:')[-1].strip()}")
    
    # Return success status
    return len(result.failures) == 0 and len(result.errors) == 0


def run_specific_test(test_module: str):
    """Run tests from a specific module."""
    
    print(f"🧪 Running tests from: {test_module}")
    print("=" * 40)
    
    loader = unittest.TestLoader()
    suite = loader.loadTestsFromName(test_module)
    
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    return len(result.failures) == 0 and len(result.errors) == 0


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Run Togai ReAct Agent tests")
    parser.add_argument("--module", "-m", help="Run specific test module (e.g., test_tools)")
    parser.add_argument("--list", "-l", action="store_true", help="List available test modules")
    
    args = parser.parse_args()
    
    if args.list:
        print("📋 Available test modules:")
        test_files = Path(__file__).parent.glob("test_*.py")
        for test_file in test_files:
            if test_file.name != "test_suite.py":
                print(f"  - {test_file.stem}")
        sys.exit(0)
    elif args.module:
        success = run_specific_test(args.module)
    else:
        success = run_all_tests()
        
    sys.exit(0 if success else 1)
