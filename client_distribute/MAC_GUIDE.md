# 🍎 macOS Installation Guide - Togai ReAct Agent

Step-by-step installation guide for macOS users.

## 📋 Prerequisites for macOS

### 1. Check Python Installation

Open **Terminal** (press `Cmd + Space`, type "Terminal") and check your Python version:

```bash
python3 --version
```

You need **Python 3.8 or higher**. macOS usually comes with Python 3 pre-installed.

### 2. Install Python (if needed)

If you need to install or upgrade Python:

**Option A: Using Homebrew (Recommended)**

```bash
# Install Homebrew (if not already installed)
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install Python
brew install python@3.11
```

**Option B: Official Installer**

1. Download from [python.org](https://www.python.org/downloads/macos/)
2. Run the installer package
3. Follow the installation wizard

### 3. Verify Installation

```bash
python3 --version
pip3 --version
```

## 🚀 Installation Steps

### Step 1: Open Terminal

1. Press `Cmd + Space`
2. Type "Terminal" and press Enter
3. Or find Terminal in Applications → Utilities

### Step 2: Navigate to Package Directory

```bash
# Change to your download directory (example)
cd ~/Downloads/client_distribute
```

### Step 3: Install the Package

**Option A: Using pip3 (Recommended)**

```bash
# Navigate to packages folder
cd packages

# Install the wheel package
pip3 install togai_react-0.1.0-py3-none-any.whl
```

**Option B: User Installation (if permission issues)**

```bash
# Install for current user only
pip3 install --user togai_react-0.1.0-py3-none-any.whl
```

**Option C: Using Virtual Environment (Best Practice)**

```bash
# Create virtual environment
python3 -m venv togai_env

# Activate virtual environment
source togai_env/bin/activate

# Install package
pip install togai_react-0.1.0-py3-none-any.whl
```

### Step 4: Set Up Environment Variables

```bash
# Copy the environment template
cp .env.example .env

# Edit the .env file using nano (or your preferred editor)
nano .env
```

In the editor, add your OpenAI API key:

```text
OPENAI_API_KEY=your_api_key_here
```

**Save and exit nano**: Press `Ctrl + X`, then `Y`, then `Enter`

### Step 5: Verify Installation

```bash
python3 examples/test_installation.py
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

## 🧪 Run Example Programs

### Basic Demo

```bash
python3 examples/basic_client.py
```

### Business Intelligence Demo

```bash
python3 examples/business_demo.py
```

## 🔧 macOS-Specific Troubleshooting

### Issue 1: Command Not Found

**Error**: `python: command not found`

**Solution**: Use `python3` instead of `python` on macOS:

```bash
python3 --version
pip3 install package_name
```

### Issue 2: Permission Denied

**Error**: `Permission denied` when installing

**Solutions**:

```bash
# Option 1: User installation
pip3 install --user togai_react-0.1.0-py3-none-any.whl

# Option 2: Use sudo (not recommended)
sudo pip3 install togai_react-0.1.0-py3-none-any.whl

# Option 3: Virtual environment (recommended)
python3 -m venv myenv
source myenv/bin/activate
pip install togai_react-0.1.0-py3-none-any.whl
```

### Issue 3: Xcode Command Line Tools

**Error**: `xcrun: error: invalid active developer path`

**Solution**: Install Xcode Command Line Tools:

```bash
xcode-select --install
```

### Issue 4: SSL Certificate Error

**Error**: `SSL: CERTIFICATE_VERIFY_FAILED`

**Solution**: Update certificates:

```bash
# Update certificates
/Applications/Python\ 3.11/Install\ Certificates.command

# Or install certificates package
pip3 install --upgrade certifi
```

### Issue 5: Multiple Python Versions

If you have multiple Python versions, use specific commands:

```bash
# Check available Python versions
ls /usr/bin/python*

# Use specific version
python3.11 --version
pip3.11 install package_name
```

## 🔐 macOS Security

### Allow Terminal Access

macOS may ask for permission to access files:

1. **System Preferences** → **Security & Privacy**
2. **Privacy** tab → **Full Disk Access**
3. **Add Terminal** if needed

### Gatekeeper Issues

If macOS blocks the installation:

```bash
# Temporarily allow unsigned packages (be careful!)
sudo spctl --master-disable

# Re-enable after installation
sudo spctl --master-enable
```

## 📂 macOS File Paths

Common locations on macOS:

- **Downloads**: `~/Downloads/`
- **Desktop**: `~/Desktop/`
- **User Home**: `~/` (equivalent to `/Users/YourName/`)
- **Python packages**: `~/Library/Python/3.11/lib/python/site-packages/`

## 🎯 Quick Start for macOS

Create a test script:

```bash
# Create test file
cat > test_togai.py << 'EOF'
from togai_react import ReactAgent
from togai_react.tools.basic import CalculatorTool

# Test the installation
print("Testing Togai ReAct Agent...")

# Create agent (without OpenAI client for testing)
agent = ReactAgent()
agent.register_tool(CalculatorTool())

print("✅ Installation successful!")
print(f"Registered tools: {len(agent.list_tools())}")
EOF

# Run the test
python3 test_togai.py
```

## 🍺 Using Homebrew for Everything

For a complete Homebrew-based setup:

```bash
# Install Python and pip
brew install python@3.11

# Install the package
pip3 install togai_react-0.1.0-py3-none-any.whl

# Verify installation
python3 -c "import togai_react; print('✅ Success!')"
```

## 🔄 Virtual Environment Best Practices

**Recommended workflow**:

```bash
# Create project directory
mkdir ~/togai_project
cd ~/togai_project

# Create virtual environment
python3 -m venv venv

# Activate environment
source venv/bin/activate

# Install package
pip install path/to/togai_react-0.1.0-py3-none-any.whl

# Work with package
python examples/basic_client.py

# Deactivate when done
deactivate
```

## 🌟 macOS-Specific Features

### Use with Shortcuts App

Create a macOS Shortcut for quick access:

1. **Open Shortcuts app**
2. **Create new shortcut**
3. **Add "Run Shell Script" action**
4. **Script**: `cd ~/Downloads/client_distribute && python3 examples/basic_client.py`

### Integration with Finder

Right-click in Finder → **Services** → **New Terminal at Folder** to open Terminal in the current directory.

## ✅ macOS Installation Checklist

- [ ] Python 3.8+ installed (check with `python3 --version`)
- [ ] Terminal app accessible
- [ ] Package downloaded and extracted
- [ ] Virtual environment created (recommended)
- [ ] Package installed successfully
- [ ] Environment file configured with API key
- [ ] Test script runs without errors
- [ ] Security permissions granted if needed
- [ ] Ready to use!

---

**Next Steps**:

- Check out the [Usage Guide](USAGE_GUIDE.md) for detailed examples
- Run `python3 examples/basic_client.py` to see the agent in action
- Consider setting up a virtual environment for project isolation
