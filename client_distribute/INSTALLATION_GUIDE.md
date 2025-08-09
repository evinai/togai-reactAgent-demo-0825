# 🔧 Installation Guide - Togai ReAct Agent

This guide will walk you through installing the Togai ReAct Agent package on your system.

## ⚡ Complete Setup Workflow

**IMPORTANT:** Follow this exact order for a fully functional application:

### 🎯 Phase 1: System Preparation
1. **� Verify Python** → Ensure Python 3.8+ is installed
2. **📁 Navigate to Package** → `cd` to the client_distribute folder
3. **🔍 Check Contents** → Verify all files are present

### 🎯 Phase 2: Package Installation  
4. **📦 Install Package** → `pip install packages/togai_react-0.1.0-py3-none-any.whl`
5. **🧪 Test Installation** → `python examples/test_installation.py`

### 🎯 Phase 3: API Configuration
6. **� Get OpenAI API Key** → Visit [OpenAI Platform](https://platform.openai.com/api-keys)
7. **📋 Copy Environment Template** → `cp .env.example .env`
8. **✏️ Edit Environment File** → Add your API key to `.env`
9. **🔐 Verify API Setup** → Test with examples

### 🎯 Phase 4: Application Testing
10. **🚀 Run Basic Demo** → `python examples/basic_client.py`
11. **📊 Run Business Demo** → `python examples/business_demo.py`
12. **📄 Check Generated Reports** → Review `reports/` folder

### 🎯 Phase 5: Ready for Development
13. **📚 Read Documentation** → Study `USAGE_GUIDE.md`
14. **🔧 Build Custom Applications** → Start your own projects

**Why this order?** Each step builds on the previous one, ensuring no missing dependencies or configuration issues.

## 📋 Prerequisites

Before installing, ensure you have:

- **Python 3.8 or higher** installed
- **Internet connection** for downloading dependencies
- **OpenAI API key** (get one at [OpenAI Platform](https://platform.openai.com/api-keys))

## 🚀 Installation Methods

### Method 1: Install from Wheel (Recommended)

The fastest and most reliable installation method:

```bash
# Navigate to the packages directory
cd packages

# Install the wheel package
pip install togai_react-0.1.0-py3-none-any.whl
```

### Method 2: Install from Source Distribution

Alternative installation method:

```bash
# Navigate to the packages directory
cd packages

# Install from source
pip install togai_react-0.1.0.tar.gz
```

### Method 3: Using UV (Ultra-fast)

If you have UV package manager installed:

```bash
# Navigate to the packages directory
cd packages

# Install with UV
uv pip install togai_react-0.1.0-py3-none-any.whl
```

## ⚙️ Environment Setup

### 🔑 Complete API Key Setup (Step-by-Step)

#### Step 1: Get Your OpenAI API Key

1. **Visit OpenAI Platform**: Go to [https://platform.openai.com/api-keys](https://platform.openai.com/api-keys)
2. **Sign In/Sign Up**: Log in to your OpenAI account (create one if needed)
3. **Add Billing**: Add a payment method to your account (required for API usage)
4. **Create API Key**: Click "Create new secret key"
5. **Copy the Key**: Copy the key that starts with `sk-` (you won't see it again!)
6. **Save Securely**: Store the key somewhere safe

#### Step 2: Set Up Environment File

```bash
# 1. Copy the environment template
cp .env.example .env

# 2. Open the .env file in your preferred editor
# Windows: notepad .env
# macOS: open .env
# Linux: nano .env
```

#### Step 3: Configure Your .env File

Replace `your_openai_api_key_here` with your actual API key:

```bash
# Before (in .env file):
OPENAI_API_KEY=your_openai_api_key_here

# After (with your real key):
OPENAI_API_KEY=sk-proj-your-actual-key-here...
```

**⚠️ Important Security Notes:**
- Never share your API key publicly
- Never commit .env files to git repositories  
- Regenerate keys if accidentally exposed

#### Step 4: Verify API Key Setup

Test that your API key works:

```bash
python examples/test_installation.py
```

Look for this output:
```text
✅ OpenAI API key found in environment
🔑 Key: sk-proj-...IKAA
```

### 💰 OpenAI API Usage & Costs

**Important Cost Information:**
- OpenAI API usage is **pay-per-use** (not subscription)
- Basic demos use ~$0.01-0.05 per run
- Business intelligence demos use ~$0.10-0.25 per run
- Set up billing alerts in your OpenAI dashboard

**Free Credits:**
- New accounts get $5 in free credits
- Enough for extensive testing of this package

### 2. Verify Dependencies

The package will automatically install these dependencies:

- `openai>=1.0.0` - OpenAI API client
- `httpx>=0.24.0` - HTTP client for API calls
- `python-dotenv>=0.19.0` - Environment variable management
- `pydantic>=2.0.0` - Data validation

## ✅ Verify Installation

### Quick Verification

Run the installation test script:

```bash
python examples/test_installation.py
```

Expected output:
```text
🧪 Testing Togai ReAct Agent Installation
✅ Package imported successfully
✅ ReactAgent class available
✅ All tools imported successfully
✅ Agent can be created
✅ Tools can be registered
🎉 Installation verified - ready to use!
```

### Manual Verification

Test the installation manually:

```python
# Test basic import
from togai_react import ReactAgent
from togai_react.tools.basic import CalculatorTool
print("✅ Installation successful!")
```

## 🔧 Comprehensive Troubleshooting

### 🛡️ Pre-Installation Checklist

Before starting, verify:
- [ ] Python 3.8+ installed: `python --version`
- [ ] Pip working: `pip --version`  
- [ ] Internet connection available
- [ ] You have the complete client_distribute folder
- [ ] All package files are present in `packages/` folder

### ❌ Common Installation Issues

#### 1. Python Version Error
```text
ERROR: Package requires Python '>=3.8' but the running Python is 3.7
```

**Solutions:**
- **Windows**: Download Python 3.11+ from [python.org](https://www.python.org/downloads/)
- **macOS**: `brew install python@3.11` or download from python.org
- **Linux**: `sudo apt install python3.11` (Ubuntu) or equivalent

**Verify Fix:** `python --version` should show 3.8+

#### 2. Package File Not Found
```text
ERROR: Could not find a version that satisfies the requirement
```

**Solutions:**
1. **Check you're in the right directory:**
   ```bash
   pwd  # Should end with client_distribute
   ls packages/  # Should show .whl and .tar.gz files
   ```

2. **Use full path if needed:**
   ```bash
   pip install ./packages/togai_react-0.1.0-py3-none-any.whl
   ```

#### 3. Permission Denied
```text
ERROR: Could not install packages due to an EnvironmentError: [Errno 13] Permission denied
```

**Solutions:**
- **Option 1 - User install:** `pip install --user packages/togai_react-0.1.0-py3-none-any.whl`
- **Option 2 - Virtual environment (Recommended):**
  ```bash
  python -m venv myenv
  source myenv/bin/activate  # Linux/Mac
  # or myenv\Scripts\activate  # Windows
  pip install packages/togai_react-0.1.0-py3-none-any.whl
  ```

#### 4. Network/Proxy Issues
```text
ERROR: Could not fetch URL
```

**Solution:** Install offline (packages included):
```bash
pip install --no-deps packages/togai_react-0.1.0-py3-none-any.whl
# Then install dependencies separately if needed
pip install openai httpx python-dotenv pydantic
```

### 🔑 API Key Configuration Issues

#### 1. Missing .env File
```text
Warning: .env file not found
```

**Solution:** 
```bash
# Check if file exists
ls -la .env

# If missing, copy template
cp .env.example .env
```

#### 2. Invalid API Key Format
```text
openai.AuthenticationError: Incorrect API key provided
```

**Solutions:**
1. **Check key format:** Should start with `sk-proj-` or `sk-`
2. **Check for extra spaces:** Remove any leading/trailing spaces
3. **Regenerate key:** Create a new key at OpenAI Platform

#### 3. API Key Not Loaded
```text
Warning: No OpenAI API key found
```

**Solutions:**
1. **Check .env file location:** Must be in same directory as examples
2. **Check .env syntax:** Should be `OPENAI_API_KEY=your_key` (no spaces around =)
3. **Restart Python session** after editing .env

### 🧪 Testing & Verification Issues

#### 1. Import Errors After Installation
```text
ImportError: No module named 'togai_react'
```

**Solutions:**
1. **Verify installation:**
   ```bash
   pip list | grep togai
   # Should show: togai-react 0.1.0
   ```

2. **Check Python path conflicts:**
   ```bash
   python -c "import sys; print(sys.path)"
   ```

3. **Reinstall in clean environment:**
   ```bash
   pip uninstall togai-react
   pip install packages/togai_react-0.1.0-py3-none-any.whl
   ```

#### 2. Examples Don't Run
```text
ModuleNotFoundError: No module named 'openai'
```

**Solution:** Install dependencies:
```bash
pip install -r requirements.txt
```

#### 3. API Connection Issues
```text
httpx.ConnectError: [Errno 11001] getaddrinfo failed
```

**Solutions:**
- Check internet connection
- Try different network (corporate firewalls may block)
- Use mobile hotspot for testing

### 🔄 Environment & Dependencies

#### 1. Virtual Environment Recommended

For isolation and avoiding conflicts:
```bash
# Create virtual environment
python -m venv togai_env

# Activate (Linux/Mac)
source togai_env/bin/activate

# Activate (Windows)
togai_env\Scripts\activate

# Install package
pip install packages/togai_react-0.1.0-py3-none-any.whl

# Verify
python examples/test_installation.py
```

#### 2. Dependency Conflicts

If you have conflicting packages:
```bash
# Check current packages
pip list

# Create fresh environment
python -m venv fresh_env
source fresh_env/bin/activate  # or fresh_env\Scripts\activate
pip install packages/togai_react-0.1.0-py3-none-any.whl
```

### 🆘 Emergency Troubleshooting

If nothing works, try this complete reset:

```bash
# 1. Create completely fresh environment
python -m venv emergency_env
source emergency_env/bin/activate  # Linux/Mac
# or emergency_env\Scripts\activate  # Windows

# 2. Upgrade pip
pip install --upgrade pip

# 3. Install package with verbose output
pip install -v packages/togai_react-0.1.0-py3-none-any.whl

# 4. Test step by step
python -c "import togai_react; print('Import OK')"
python examples/test_installation.py
```

### Getting Help

If you encounter issues not covered here:

1. **Check Python version**: `python --version`
2. **Check pip version**: `pip --version`
3. **Try virtual environment**:
   ```bash
   python -m venv test_env
   source test_env/bin/activate  # Linux/Mac
   # or
   test_env\Scripts\activate  # Windows
   pip install togai_react-0.1.0-py3-none-any.whl
   ```

## 🎯 Next Steps

After successful installation:

1. **Run Basic Demo**: `python examples/basic_client.py`
2. **Try Business Demo**: `python examples/business_demo.py`
3. **Read Usage Guide**: See [USAGE_GUIDE.md](USAGE_GUIDE.md)
4. **Platform-specific guides**: [Windows](WINDOWS_GUIDE.md) | [macOS](MAC_GUIDE.md)

## 🔄 Uninstalling

To remove the package:

```bash
pip uninstall togai-react
```

## 📦 Installation Verification Checklist

- [ ] Python 3.8+ installed
- [ ] Package installed successfully
- [ ] OpenAI API key configured
- [ ] Test script runs without errors
- [ ] Basic demo works
- [ ] Ready to use!

---

**Next**: Once installation is complete, proceed to the [Usage Guide](USAGE_GUIDE.md) to learn how to use the package.
