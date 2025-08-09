# 🚀 Togai ReAct Agent - Build and Test Automation
# =================================================

.PHONY: help clean build test install install-dist demo test-dist test-installed all

# Default target
help:
	@echo "🛠️  Togai ReAct Agent - Build & Test Commands (UV)"
	@echo "=================================================="
	@echo ""
	@echo "📦 Build Commands:"
	@echo "  make build       - Build distribution packages (wheel + sdist)"
	@echo "  make uv-build    - Build using UV build script"
	@echo "  make clean       - Clean build artifacts and cache files"
	@echo ""
	@echo "🧪 Test Commands:"
	@echo "  make test        - Run test suite"
	@echo "  make test-dist   - Test distribution packages"
	@echo "  make test-installed - Test installed package"
	@echo ""
	@echo "🔧 Install Commands:"
	@echo "  make install     - Install package in development mode (UV)"
	@echo "  make install-dist - Install from distribution package (UV)"
	@echo ""
	@echo "🎯 Demo Commands:"
	@echo "  make demo        - Run demo script to validate functionality"
	@echo ""
	@echo "🚀 Combined Commands:"
	@echo "  make all         - Full build, test, and validation cycle"
	@echo ""
	@echo "📋 Utility Commands:"
	@echo "  make info        - Show package and environment info"
	@echo "  make setup       - Setup UV build environment"

# Clean build artifacts
clean:
	@echo "🧹 Cleaning build artifacts..."
	@cd togai-react-package-demo && \
	rm -rf build/ dist/ *.egg-info/ && \
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true && \
	find . -type f -name "*.pyc" -delete && \
	find . -type f -name "*.pyo" -delete
	@echo "✅ Clean complete!"

# Build distribution packages
build: clean
	@echo "📦 Building distribution packages..."
	@cd togai-react-package-demo && \
	uv build
	@echo "✅ Build complete! Packages created in togai-react-package-demo/dist/"
	@ls -la togai-react-package-demo/dist/

# Alternative build using script
uv-build: 
	@echo "📦 Building with UV script..."
	@python scripts/uv_build.py

# Setup UV environment
setup:
	@echo "🔧 Setting up UV build environment..."
	@python scripts/setup_build.py

# Install package in development mode
install:
	@echo "🔧 Installing package in development mode..."
	@cd togai-react-package-demo && \
	uv pip install -e .
	@echo "✅ Development installation complete!"

# Install from distribution package
install-dist: build
	@echo "🔧 Installing from distribution package..."
	@cd togai-react-package-demo && \
	uv pip uninstall -y togai-react 2>/dev/null || true && \
	uv pip install dist/togai_react-*.whl
	@echo "✅ Distribution installation complete!"

# Run test suite
test:
	@echo "🧪 Running test suite..."
	@python tests/run_tests.py
	@echo "✅ Tests complete!"

# Test distribution packages
test-dist: build
	@echo "🧪 Testing distribution packages..."
	@python scripts/test_dist.py
	@echo "✅ Distribution tests complete!"

# Test installed package
test-installed:
	@echo "🧪 Testing installed package..."
	@python scripts/test_installed.py
	@echo "✅ Installed package tests complete!"

# Run demo
demo:
	@echo "🎯 Running demo to validate functionality..."
	@python scripts/demo_validator.py
	@echo "✅ Demo complete!"

# Show package info
info:
	@echo "📋 Package and Environment Information"
	@echo "====================================="
	@echo "Python version: $$(python --version)"
	@echo "UV version: $$(uv --version)"
	@echo "Current directory: $$(pwd)"
	@echo ""
	@echo "📦 Package files:"
	@ls -la togai-react-package-demo/dist/ 2>/dev/null || echo "No distribution files found (run 'make build' first)"
	@echo ""
	@echo "🔍 Installed packages:"
	@uv pip list | grep -E "(togai|build|wheel)" || echo "No relevant packages found"

# Full build and test cycle
all: clean build install-dist test test-dist test-installed demo
	@echo ""
	@echo "🎉 Full build and test cycle complete!"
	@echo "✅ All checks passed - package is ready for distribution!"
