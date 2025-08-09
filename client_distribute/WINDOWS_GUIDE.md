# 🖥️ Windows Installation Guide - Togai ReAct Agent

Step-by-step installation guide for Windows users.

## 📋 Prerequisites for Windows

### 1. Check Python Installation

Open **Command Prompt** (`cmd`) or **PowerShell** and check your Python version:

```powershell
python --version
```

or

```powershell
python3 --version
```

You need **Python 3.8 or higher**. If you don't have Python or need to upgrade:

### 2. Install Python (if needed)

1. **Download Python** from [python.org](https://www.python.org/downloads/windows/)
2. **Choose the latest version** (3.11+ recommended)
3. **Important**: Check "Add Python to PATH" during installation
4. **Verify installation**:
   ```powershell
   python --version
   ```

## 🚀 Installation Steps

### Step 1: Open Command Prompt

1. Press `Windows + R`
2. Type `cmd` and press Enter
3. Or search "Command Prompt" in Start menu

### Step 2: Navigate to Package Directory

```powershell
# Change to your download directory (example)
cd C:\Users\YourName\Downloads\client_distribute
```

### Step 3: Install the Package

**Option A: Using pip (Recommended)**

```powershell
# Navigate to packages folder
cd packages

# Install the wheel package
pip install togai_react-0.1.0-py3-none-any.whl
```

**Option B: If you get permission errors**

```powershell
# Install for current user only
pip install --user togai_react-0.1.0-py3-none-any.whl
```

**Option C: Using PowerShell as Administrator**

1. Right-click **PowerShell** → "Run as Administrator"
2. Run the installation command

### Step 4: Set Up Environment Variables

1. **Copy the environment template**:
   ```powershell
   copy .env.example .env
   ```

2. **Edit the .env file**:
   - Open `.env` in **Notepad** or any text editor
   - Add your OpenAI API key:
     ```text
     OPENAI_API_KEY=your_api_key_here
     ```
   - Save the file

### Step 5: Verify Installation

```powershell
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

## 🧪 Run Example Programs

### Basic Demo

```powershell
python examples/basic_client.py
```

### Business Intelligence Demo

```powershell
python examples/business_demo.py
```

## 🔧 Windows-Specific Troubleshooting

### Issue 1: Python Not Found

**Error**: `'python' is not recognized as an internal or external command`

**Solution**:
1. Try `python3` instead of `python`
2. Or reinstall Python with "Add to PATH" checked
3. Or use full path: `C:\Python311\python.exe`

### Issue 2: pip Not Found

**Error**: `'pip' is not recognized as an internal or external command`

**Solution**:
```powershell
# Try these alternatives
python -m pip install togai_react-0.1.0-py3-none-any.whl
# or
python3 -m pip install togai_react-0.1.0-py3-none-any.whl
```

### Issue 3: PowerShell Execution Policy

**Error**: `execution of scripts is disabled on this system`

**Solution**:
1. Open **PowerShell as Administrator**
2. Run: `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`
3. Type `Y` to confirm

### Issue 4: Windows Defender / Antivirus

If Windows Defender blocks the installation:

1. **Open Windows Security**
2. **Go to Virus & threat protection**
3. **Add exclusion** for your download folder
4. **Re-run installation**

### Issue 5: Virtual Environment (Recommended)

For a clean installation:

```powershell
# Create virtual environment
python -m venv togai_env

# Activate it
togai_env\Scripts\activate

# Install package
cd packages
pip install togai_react-0.1.0-py3-none-any.whl

# Test installation
cd ..
python examples/test_installation.py
```

## 📂 Windows File Paths

Windows uses backslashes (`\`) in paths. Here are common locations:

- **Downloads**: `C:\Users\YourName\Downloads\`
- **Desktop**: `C:\Users\YourName\Desktop\`
- **Python**: `C:\Python311\` (version may vary)

## 🎯 Quick Start for Windows

Once installed, create a test file:

1. **Open Notepad**
2. **Copy this code**:
   ```python
   from togai_react import ReactAgent
   from togai_react.tools.basic import CalculatorTool
   
   # Test the installation
   print("Testing Togai ReAct Agent...")
   
   # Create agent (without OpenAI client for testing)
   agent = ReactAgent()
   agent.register_tool(CalculatorTool())
   
   print("✅ Installation successful!")
   print(f"Registered tools: {len(agent.list_tools())}")
   ```

3. **Save as** `test_togai.py` in your Downloads folder
4. **Open Command Prompt** and run:
   ```powershell
   cd C:\Users\YourName\Downloads
   python test_togai.py
   ```

## 🔄 Updating the Package

To update to a newer version:

```powershell
# Uninstall old version
pip uninstall togai-react

# Install new version
pip install new_togai_react-version.whl
```

## 📱 Windows 11 Users

Windows 11 users can also use **Windows Terminal** for a better experience:

1. **Install Windows Terminal** from Microsoft Store
2. **Open Windows Terminal**
3. **Follow the same commands** as above

## ✅ Windows Installation Checklist

- [ ] Python 3.8+ installed and in PATH
- [ ] Command Prompt or PowerShell working
- [ ] Package downloaded and extracted
- [ ] Virtual environment created (optional but recommended)
- [ ] Package installed successfully
- [ ] Environment file configured with API key
- [ ] Test script runs without errors
- [ ] Ready to use!

---

**Next Steps**: 
- Try the [Usage Guide](USAGE_GUIDE.md) for examples
- Run `python examples/basic_client.py` to see it in action
