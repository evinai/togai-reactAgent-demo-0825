# 🚀 Installation and Usage Guide

## Quick Start

### 1. Installation

#### Development Installation (Recommended for Demo)
```bash
# Clone or download the demo repository
cd togai-reactAgent-demo-0825

# Install in development mode
cd togai-react-package-demo
pip install -e .

# Or install dependencies directly
pip install -r requirements.txt
```

#### Production Installation (When Package is Published)
```bash
# Will be available when published to PyPI
pip install togai-react
```

### 2. Environment Setup

Create a `.env` file in the project root:
```bash
# Required: OpenAI API Key
OPENAI_API_KEY=your_openai_api_key_here

# Optional: For web search functionality
SERPAPI_KEY=your_serpapi_key_here
```

### 3. Basic Usage

```python
from openai import OpenAI
from togai_react import ReactAgent, CalculatorTool

# Initialize
client = OpenAI()
agent = ReactAgent(client, model="gpt-4o-mini")

# Register tools
agent.register_tool(CalculatorTool())

# Query the agent
result = agent.query("What is 15% of 250?")
print(result)
```

## 📚 Examples

### Running the Examples

```bash
# Basic usage example
python examples/basic_usage.py

# Business intelligence demo
python examples/business_intelligence.py
```

### Jupyter Notebook Demos

```bash
# Start Jupyter and run the demos
jupyter notebook notebooks/react_agent_v2_demo.ipynb
jupyter notebook notebooks/data_analysis_demo.ipynb
```

## 🔧 Advanced Configuration

### Custom Agent Settings

```python
from togai_react import ReactAgent

agent = ReactAgent(
    client=client,
    model="gpt-4o",           # Use GPT-4 for better reasoning
    temperature=0.1,          # Low temperature for consistency
    max_turns=10,            # Limit reasoning turns
    system_prompt="Custom system prompt here"
)
```

### Creating Custom Tools

```python
from togai_react.core.types import Tool, ToolResult

class CustomTool(Tool):
    @property
    def name(self) -> str:
        return "custom_tool"
    
    @property 
    def description(self) -> str:
        return "Description of what this tool does"
    
    def execute(self, input_str: str) -> ToolResult:
        try:
            # Tool logic here
            result = "tool output"
            return ToolResult(success=True, result=result)
        except Exception as e:
            return ToolResult(success=False, error_message=str(e))

# Register with agent
agent.register_tool(CustomTool())
```

## 🏢 Business Intelligence Tools

### Available Business Tools

- **ProductSearchTool**: Search and analyze product catalogs
- **CustomerAnalyticsTool**: Customer segmentation and analysis
- **SalesAnalyticsTool**: Sales performance and trend analysis

### Business Data Format

Place JSON data files in the `data/` directory:

```
data/
├── products.json     # Product catalog
├── customers.json    # Customer information
└── sales.json       # Sales transactions
```

### Example Business Query

```python
from togai_react.tools.business import ProductSearchTool, CustomerAnalyticsTool

agent.register_tool(ProductSearchTool("data/products.json"))
agent.register_tool(CustomerAnalyticsTool("data/customers.json"))

result = agent.query(
    "Find our top 3 products by revenue and identify "
    "which customer segment purchases them most"
)
```

## 🧪 Testing

### Running Tests

```bash
# Run all tests
python tests/test_suite.py

# Run specific test module
python tests/test_suite.py --module test_tools

# Run with verbose output
python tests/test_suite.py -v

# List available test modules
python tests/test_suite.py --list
```

### Test Coverage

The test suite covers:
- ✅ Basic tool functionality
- ✅ Agent tool registration
- ✅ Error handling
- ✅ Safety mechanisms
- ⚠️ Integration tests (require API key)

## 🐛 Troubleshooting

### Common Issues

#### 1. OpenAI API Key Not Set
```
Error: OpenAI API key not found
```
**Solution**: Add your API key to `.env` file or environment variables.

#### 2. Import Errors
```
ModuleNotFoundError: No module named 'togai_react'
```
**Solution**: Install the package with `pip install -e .` from the package directory.

#### 3. Data Files Missing
```
Error: No product data available
```
**Solution**: Ensure JSON data files are in the `data/` directory.

#### 4. JSON Parsing Errors
```
JSONDecodeError: Expecting value
```
**Solution**: Check that data files contain valid JSON format.

### Debug Mode

Enable verbose output to see the agent's reasoning process:

```python
result = agent.query("Your question here", verbose=True)
```

### Performance Optimization

- Use `gpt-4o-mini` for faster, cost-effective responses
- Set `temperature=0` for consistent outputs
- Limit `max_turns` to prevent infinite loops
- Cache frequently used data in custom tools

## 📖 API Reference

### ReactAgent Class

```python
class ReactAgent:
    def __init__(
        self, 
        client: OpenAI, 
        model: str = "gpt-4o-mini",
        temperature: float = 0.0,
        max_turns: int = 8,
        system_prompt: str = None
    )
    
    def register_tool(self, tool: Tool) -> None
    def query(self, question: str, verbose: bool = False, max_turns: int = None) -> str
    def reset(self) -> None
    def list_tools(self) -> None
```

### Tool Interface

```python
from abc import ABC, abstractmethod

class Tool(ABC):
    @property
    @abstractmethod
    def name(self) -> str: ...
    
    @property
    @abstractmethod
    def description(self) -> str: ...
    
    @abstractmethod
    def execute(self, input_str: str) -> ToolResult: ...
```

### ToolResult Type

```python
@dataclass
class ToolResult:
    success: bool
    result: Any = None
    error_message: str = None
```

## 🚀 Next Steps

1. **Explore the Examples**: Run the provided example scripts to understand capabilities
2. **Try Custom Tools**: Create tools specific to your domain or data sources
3. **Build Applications**: Integrate the agent into web apps, APIs, or workflows
4. **Scale Up**: Add more sophisticated tools, caching, and error handling
5. **Contribute**: Submit issues, improvements, or new tools to the project

## 📞 Support

- 📖 **Documentation**: Check the `docs/` folder for detailed guides
- 🐛 **Issues**: Report bugs and request features via GitHub issues
- 💬 **Questions**: Use GitHub discussions for general questions
- 🔄 **Updates**: Watch the repository for new releases and features

---

**Happy building with Togai ReAct Agents! 🎉**
