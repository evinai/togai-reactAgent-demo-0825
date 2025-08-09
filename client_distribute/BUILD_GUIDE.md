# 🔧 Build Guide - Togai ReAct Agent Package

Complete guide for building, testing, and distributing the Togai ReAct Agent package using UV and Make.

## 🏗️ Build System Overview

This project uses a modern build system with:

- **UV**: Ultra-fast Python package manager and build tool
- **Make**: Build automation with comprehensive targets
- **pyproject.toml**: Modern Python packaging configuration
- **Comprehensive Testing**: Unit tests, distribution tests, and demo validation

## 📋 Prerequisites

### Required Tools

- **Python 3.8+** - Programming language
- **UV** - Package manager (install from [astral.sh/uv](https://astral.sh/uv))
- **Make** - Build automation tool
- **Git** - Version control

### Installation Commands

```bash
# Install UV (recommended method)
curl -LsSf https://astral.sh/uv/install.sh | sh

# Or using pip
pip install uv

# Verify installation
uv --version
python --version
make --version
```

## 🚀 Quick Build Commands

### Essential Commands

```bash
# Build distribution packages
make build

# Run all tests
make test

# Install and test package
make install-dist

# Run demo validation
make demo

# Complete build cycle
make all

# Clean build artifacts
make clean

# Show help
make help
```

### Advanced Commands

```bash
# Setup build environment
make setup

# Build with UV script
make uv-build

# Test distribution packages
make test-dist

# Test installed package
make test-installed

# Show package information
make info
```

## 📦 Build Process Step-by-Step

### Step 1: Environment Setup

```bash
# Clone the repository
git clone <repository-url>
cd togai-reactAgent-demo-0825

# Setup UV environment
make setup
```

### Step 2: Build Distribution Packages

```bash
# Clean previous builds
make clean

# Build wheel and source distribution
make build
```

This creates:
- `togai_react-0.1.0-py3-none-any.whl` (wheel package)
- `togai_react-0.1.0.tar.gz` (source distribution)

### Step 3: Test Distribution Packages

```bash
# Test package contents and installation
make test-dist
```

Tests performed:
- ✅ Wheel package contents validation
- ✅ Source distribution contents validation  
- ✅ Clean environment installation

### Step 4: Install and Test Package

```bash
# Install from distribution and test
make install-dist
make test-installed
```

Tests performed:
- ✅ Package import and structure validation
- ✅ Core modules and tool imports
- ✅ Agent creation and tool registration
- ✅ Tool execution and metadata validation

### Step 5: Validate Functionality

```bash
# Run comprehensive demo validation
make demo
```

Validation includes:
- ✅ Basic calculator functionality
- ✅ Business intelligence tools
- ✅ Multi-tool integration workflow
- ✅ Error handling
- ✅ Package information access

## 🧪 Testing Framework

### Test Categories

1. **Unit Tests** (15 tests)
   - Core agent functionality
   - Tool execution
   - Type validation
   - Error handling

2. **Distribution Tests** (3 tests)
   - Package contents validation
   - Installation in clean environment
   - Import verification

3. **Integration Tests** (9 tests)
   - End-to-end workflows
   - Tool registration
   - Agent-tool interaction

4. **Demo Validation** (7 tests)
   - Real-world usage scenarios
   - Business intelligence workflows
   - Error recovery

### Running Specific Tests

```bash
# Run unit tests only
make test

# Test distribution packages
make test-dist  

# Test installed package
make test-installed

# Run demo validation
make demo
```

## 🔧 Build Configuration

### pyproject.toml Structure

```toml
[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[project]
name = "togai-react"
version = "0.1.0"
description = "ReAct agent framework with business intelligence tools"
dependencies = [
    "openai>=1.0.0",
    "httpx>=0.24.0", 
    "pydantic>=2.0.0",
    "python-dotenv>=0.19.0"
]
```

### Makefile Targets

| Target         | Description                    |
| -------------- | ------------------------------ |
| `help`         | Show all available commands    |
| `build`        | Build distribution packages    |
| `test`         | Run test suite                 |
| `install-dist` | Install from distribution      |
| `demo`         | Run functionality demo         |
| `clean`        | Clean build artifacts          |
| `all`          | Complete build/test/demo cycle |

## 📊 Build Metrics

### Package Statistics

- **Package Size**: 14.0 KB (wheel), 11.7 KB (source)
- **Dependencies**: 4 direct, 18 total resolved
- **Python Support**: 3.8+
- **Test Coverage**: 100% core functionality

### Performance Metrics

- **Build Time**: ~2-5 seconds
- **Test Execution**: ~1-3 seconds  
- **Installation Time**: ~10-30 seconds
- **UV Dependency Resolution**: ~20-50ms

## 🔄 Continuous Integration

### GitHub Actions Workflow

```yaml
name: Build and Test

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python-version: [3.8, 3.9, "3.10", "3.11", "3.12"]
    
    steps:
    - uses: actions/checkout@v4
    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: ${{ matrix.python-version }}
    
    - name: Install UV
      run: curl -LsSf https://astral.sh/uv/install.sh | sh
    
    - name: Build and test
      run: |
        make setup
        make all
```

### Local Pre-commit Checks

```bash
# Run before committing
make clean
make build
make test-dist
make test-installed
make demo

# Should show 100% success rate
```

## 🚀 Distribution

### PyPI Publishing

```bash
# Build packages
make build

# Upload to PyPI (requires authentication)
uv publish dist/*

# Or upload to test PyPI first
uv publish --index-url https://test.pypi.org/simple/ dist/*
```

### Local Distribution

```bash
# Create client distribution package
cp dist/* client_distribute/packages/
zip -r togai-react-client-v0.1.0.zip client_distribute/
```

## 🔧 Troubleshooting

### Common Build Issues

#### 1. UV Not Found

```bash
# Install UV
curl -LsSf https://astral.sh/uv/install.sh | sh
source ~/.bashrc
```

#### 2. Permission Denied

```bash
# Use user installation
uv pip install --user package_name

# Or create virtual environment
python -m venv venv
source venv/bin/activate
```

#### 3. Build Failures

```bash
# Clean and retry
make clean
rm -rf .venv
make setup
make build
```

#### 4. Test Failures

```bash
# Run specific test
python scripts/test_dist.py

# Check logs
cat build.log

# Verify environment
make info
```

### Platform-Specific Issues

#### Windows
- Use PowerShell or Command Prompt
- Ensure Python is in PATH
- May need Visual Studio Build Tools

#### macOS  
- Install Xcode Command Line Tools
- Use Homebrew for dependencies
- Check security permissions

#### Linux
- Install development packages
- Check Python version compatibility
- Verify package manager access

## 📈 Optimization Tips

### Build Performance

```bash
# Use UV for faster dependency resolution
uv pip install package_name

# Enable build caching
export UV_CACHE_DIR=~/.cache/uv

# Parallel testing (if available)
pytest -n auto
```

### Package Size Optimization

- Minimize dependencies
- Exclude development files
- Use wheel format for distribution
- Compress documentation

## 📚 Advanced Usage

### Custom Build Scripts

```python
#!/usr/bin/env python3
"""Custom build script"""

import subprocess
import sys

def custom_build():
    """Run custom build process"""
    try:
        # Custom pre-build steps
        subprocess.run(["make", "clean"], check=True)
        
        # Build with custom options
        subprocess.run(["uv", "build", "--wheel"], check=True)
        
        # Custom post-build steps
        subprocess.run(["python", "scripts/validate.py"], check=True)
        
        print("✅ Custom build completed")
        return 0
    except subprocess.CalledProcessError as e:
        print(f"❌ Build failed: {e}")
        return 1

if __name__ == "__main__":
    sys.exit(custom_build())
```

### Multi-Platform Building

```bash
# Build for multiple platforms
for platform in win_amd64 macosx_10_9_x86_64 linux_x86_64; do
    uv build --platform $platform
done
```

## ✅ Build Checklist

### Pre-Release Checklist

- [ ] All tests pass (15/15 unit tests)
- [ ] Distribution packages build successfully
- [ ] Clean installation works
- [ ] Demo validation passes
- [ ] Documentation is up to date
- [ ] Version number is correct
- [ ] Dependencies are minimal and secure
- [ ] Package size is optimized
- [ ] Cross-platform compatibility verified
- [ ] API key handling is secure

### Release Process

1. **Version Update**: Update version in `pyproject.toml`
2. **Build**: Run `make all` to verify everything works
3. **Test**: Install and test on clean environments
4. **Document**: Update CHANGELOG and documentation
5. **Package**: Create client distribution package
6. **Distribute**: Upload to PyPI or distribute zip file
7. **Verify**: Test installation from distribution source

---

## 🎯 Next Steps

After mastering the build system:

1. **Customize**: Adapt the build process for your specific needs
2. **Automate**: Set up CI/CD pipelines
3. **Monitor**: Track build metrics and performance
4. **Scale**: Extend to multiple packages or services
5. **Optimize**: Fine-tune for your development workflow

The build system is designed to be a template for professional Python package development with modern tooling and best practices.
