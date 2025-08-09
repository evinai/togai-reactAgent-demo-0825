# 📚 Usage Guide - Togai ReAct Agent

Complete guide to using the Togai ReAct Agent framework with examples and best practices.

## 🚀 Quick Start

### Basic Usage

```python
from togai_react import ReactAgent
from togai_react.tools.basic import CalculatorTool
from openai import OpenAI

# Create OpenAI client
client = OpenAI()  # Uses OPENAI_API_KEY from environment

# Create agent
agent = ReactAgent(client)

# Register tools
agent.register_tool(CalculatorTool())

# Query the agent
result = agent.query("What is 15% of 200?")
print(result)
```

### Without OpenAI Client (Tool Testing)

```python
from togai_react import ReactAgent
from togai_react.tools.basic import CalculatorTool

# Create agent without OpenAI (for testing tools)
agent = ReactAgent()
agent.register_tool(CalculatorTool())

# Test tool directly
calc_tool = CalculatorTool()
result = calc_tool.execute("2 + 2")
print(f"Result: {result.content}")  # Output: 4
```

## 🔧 Available Tools

### Basic Tools

#### 1. CalculatorTool

Performs safe mathematical calculations:

```python
from togai_react.tools.basic import CalculatorTool

calc = CalculatorTool()

# Basic arithmetic
result = calc.execute("10 + 5")  # Returns: 15
result = calc.execute("20 * 3")  # Returns: 60
result = calc.execute("100 / 4")  # Returns: 25.0

# Advanced math
result = calc.execute("sqrt(16)")  # Returns: 4.0
result = calc.execute("2 ** 3")    # Returns: 8
result = calc.execute("sin(0)")    # Returns: 0.0
```

#### 2. WebSearchTool

Simulates web search capabilities:

```python
from togai_react.tools.basic import WebSearchTool

search = WebSearchTool()
result = search.execute("latest AI developments")
print(result.content)  # Mock search results
```

### Business Intelligence Tools

#### 1. ProductSearchTool

Analyzes product catalogs:

```python
from togai_react.tools.business import ProductSearchTool

product_tool = ProductSearchTool()

# Search by category
result = product_tool.execute("category=Software")
print(result.content)  # Product analysis results

# Search by product ID
result = product_tool.execute("product_id=PROD-001")
```

#### 2. CustomerAnalyticsTool

Customer segmentation and analytics:

```python
from togai_react.tools.business import CustomerAnalyticsTool

customer_tool = CustomerAnalyticsTool()

# Segment by value
result = customer_tool.execute("segment_by_value")
print(result.content)  # Customer segments

# Analyze behavior
result = customer_tool.execute("analyze_behavior")
```

#### 3. SalesAnalyticsTool

Sales performance metrics:

```python
from togai_react.tools.business import SalesAnalyticsTool

sales_tool = SalesAnalyticsTool()

# Monthly trends
result = sales_tool.execute("monthly_trends")
print(result.content)  # Sales trends data

# Revenue analysis
result = sales_tool.execute("revenue_analysis")
```

#### 4. ReportGeneratorTool

Generate business reports:

```python
from togai_react.tools.business import ReportGeneratorTool
import json

report_tool = ReportGeneratorTool()

# Generate JSON report
report_data = {
    "title": "Q3 Sales Analysis",
    "data": {"revenue": 125000, "growth": "15%"}
}
result = report_tool.execute(json.dumps(report_data))
print(result.content)  # Formatted report
```

## 🤖 Multi-Tool Workflows

### Business Intelligence Workflow

```python
from togai_react import ReactAgent
from togai_react.tools.basic import CalculatorTool
from togai_react.tools.business import (
    ProductSearchTool,
    CustomerAnalyticsTool,
    SalesAnalyticsTool,
    ReportGeneratorTool
)
from openai import OpenAI

# Create comprehensive agent
client = OpenAI()
agent = ReactAgent(client)

# Register all tools
agent.register_tool(CalculatorTool())
agent.register_tool(ProductSearchTool())
agent.register_tool(CustomerAnalyticsTool())
agent.register_tool(SalesAnalyticsTool())
agent.register_tool(ReportGeneratorTool())

# Complex business query
query = """
Analyze our top 3 products by revenue, segment our customers by value,
calculate the total revenue, and generate a summary report.
"""

result = agent.query(query)
print(result)
```

### Step-by-Step Tool Usage

```python
# Create agent
agent = ReactAgent()

# Add tools one by one
agent.register_tool(CalculatorTool())
print(f"Tools registered: {len(agent.list_tools())}")  # Output: 1

agent.register_tool(ProductSearchTool())
print(f"Tools registered: {len(agent.list_tools())}")  # Output: 2

# List all registered tools
for tool in agent.list_tools():
    print(f"- {tool.name}: {tool.description[:50]}...")

# Reset agent (removes all tools)
agent.reset()
print(f"Tools after reset: {len(agent.list_tools())}")  # Output: 0
```

## � Understanding Report Types

The Togai ReAct Agent generates different types of reports depending on the analysis complexity and purpose. Understanding these differences helps you choose the right approach for your needs.

### 🎯 Report Categories

#### 1. **Basic Tool Reports** 
- **Size**: ~250 bytes
- **Generation**: Instant (no AI required)
- **Purpose**: Quick tool functionality demonstration
- **Content**: Simple data summaries and counts

```json
{
  "title": "Customer Segmentation Report",
  "data": {
    "high_value": 15,
    "medium_value": 45,
    "low_value": 140
  },
  "generated_at": "2025-08-09T14:48:07.915258",
  "generated_by": "togai-react-agent",
  "format_version": "1.0"
}
```

#### 2. **AI-Powered Executive Reports**
- **Size**: ~6KB+
- **Generation**: Requires OpenAI API (30-60 seconds)
- **Purpose**: Strategic business intelligence and decision-making
- **Content**: Comprehensive analysis with insights and recommendations

```json
{
  "title": "Comprehensive Business Intelligence Report",
  "data": {
    "report_metadata": {
      "analysis_count": 4,
      "report_type": "Comprehensive Business Intelligence Analysis"
    },
    "executive_summary": "Strategic insights with specific metrics...",
    "detailed_analyses": {
      "product_performance": "Top 3 products: $3,147,156.50 contribution",
      "customer_segmentation": "High-value: 4 customers >$500K lifetime value",
      "sales_performance": "Top performer: Amanda Thompson - $3,104.72"
    },
    "recommendations": {
      "immediate_actions": [...],
      "strategic_initiatives": [...]
    }
  }
}
```

### 📈 When to Use Each Type

| Report Type           | Use Case                            | Requirements   | Best For                   |
| --------------------- | ----------------------------------- | -------------- | -------------------------- |
| **Basic Reports**     | Tool testing, quick summaries       | None           | Developers, quick checks   |
| **Executive Reports** | Strategic planning, decision-making | OpenAI API key | Business leaders, analysts |

### 🔄 Business Demo Report Flow

When you run `examples/business_demo.py`, you'll see multiple reports generated:

1. **Phase 1**: Basic Tool Demonstrations
   - `report_TIMESTAMP_1.json` - Product analysis demo
   - `report_TIMESTAMP_2.json` - Customer segmentation demo
   - Purpose: Show individual tool capabilities

2. **Phase 2**: AI-Powered Analysis (if OpenAI key available)
   - `executive_summary_TIMESTAMP.json` - Detailed business metrics
   - `comprehensive_report_TIMESTAMP.json` - Full strategic analysis
   - Purpose: Professional business intelligence

### 💡 Report Selection Guide

**Choose Basic Reports when:**
- Testing tool functionality
- Quick data verification
- No OpenAI API access
- Simple data summaries needed

**Choose AI-Powered Reports when:**
- Making strategic business decisions
- Need actionable insights and recommendations
- Preparing executive presentations
- Comprehensive business analysis required

## �🛠️ Custom Tool Development

### Creating a Custom Tool

```python
from togai_react.core.types import Tool, ToolResult

class CustomAnalyticsTool(Tool):
    def __init__(self):
        super().__init__(
            name="custom_analytics",
            description="Custom analytics tool for specific business metrics"
        )
    
    def execute(self, query: str) -> ToolResult:
        """Execute the custom analytics."""
        try:
            # Your custom logic here
            if "conversion" in query.lower():
                result = "Conversion rate: 3.2%"
            elif "retention" in query.lower():
                result = "Customer retention: 85%"
            else:
                result = "General analytics completed"
            
            return ToolResult(
                content=result,
                metadata={"tool": "custom_analytics", "processed": True}
            )
        except Exception as e:
            return ToolResult(
                content=f"Error in custom analytics: {str(e)}",
                metadata={"error": True}
            )

# Use the custom tool
custom_tool = CustomAnalyticsTool()
agent = ReactAgent()
agent.register_tool(custom_tool)

# Test the custom tool
result = custom_tool.execute("conversion rate analysis")
print(result.content)  # Output: "Conversion rate: 3.2%"
```

### Advanced Custom Tool with Data Processing

```python
import json
from typing import Dict, Any

class DataProcessorTool(Tool):
    def __init__(self):
        super().__init__(
            name="data_processor",
            description="Process and analyze structured data"
        )
    
    def execute(self, query: str) -> ToolResult:
        """Process data based on query."""
        try:
            # Parse JSON data from query
            if query.startswith("{"):
                data = json.loads(query)
                result = self._process_data(data)
            else:
                result = f"Please provide JSON data. Query: {query}"
            
            return ToolResult(
                content=result,
                metadata={"processed_at": "2025-08-09", "type": "data_analysis"}
            )
        except json.JSONDecodeError:
            return ToolResult(
                content="Invalid JSON format in query",
                metadata={"error": "json_decode_error"}
            )
        except Exception as e:
            return ToolResult(
                content=f"Processing error: {str(e)}",
                metadata={"error": "processing_error"}
            )
    
    def _process_data(self, data: Dict[str, Any]) -> str:
        """Process the data and return analysis."""
        if "sales" in data:
            total = sum(data["sales"])
            avg = total / len(data["sales"])
            return f"Sales Analysis: Total={total}, Average={avg:.2f}"
        elif "customers" in data:
            count = len(data["customers"])
            return f"Customer Analysis: Total customers={count}"
        else:
            return f"General data processing completed. Keys: {list(data.keys())}"

# Usage example
processor = DataProcessorTool()
test_data = '{"sales": [1000, 1500, 2000, 1200]}'
result = processor.execute(test_data)
print(result.content)  # Output: "Sales Analysis: Total=5700, Average=1425.00"
```

## 🔧 Error Handling

### Tool Error Handling

```python
from togai_react.tools.basic import CalculatorTool

calc = CalculatorTool()

# Invalid expression
result = calc.execute("invalid expression")
print(result.content)  # Will show error message

# Check if result has error
if hasattr(result, 'metadata') and result.metadata.get('error'):
    print("Error occurred in calculation")
else:
    print(f"Success: {result.content}")
```

### Agent Error Handling

```python
try:
    agent = ReactAgent()
    agent.register_tool(CalculatorTool())
    
    # This will work fine
    result = agent.query("Calculate 2 + 2")
    print(result)
    
except Exception as e:
    print(f"Agent error: {e}")
```

## ⚙️ Configuration

### Environment Variables

Create a `.env` file:

```text
# OpenAI Configuration
OPENAI_API_KEY=your_api_key_here
OPENAI_MODEL=gpt-3.5-turbo  # Optional, defaults to gpt-3.5-turbo

# Agent Configuration (optional)
AGENT_MAX_ITERATIONS=10
AGENT_TIMEOUT=30
```

### Loading Configuration

```python
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Use in your code
api_key = os.getenv('OPENAI_API_KEY')
model = os.getenv('OPENAI_MODEL', 'gpt-3.5-turbo')

from openai import OpenAI
client = OpenAI(api_key=api_key)
```

## 📊 Performance Tips

### Efficient Tool Registration

```python
# Register multiple tools at once
tools = [
    CalculatorTool(),
    ProductSearchTool(),
    CustomerAnalyticsTool()
]

agent = ReactAgent()
for tool in tools:
    agent.register_tool(tool)
```

### Memory Management

```python
# Reset agent to free memory
agent.reset()

# Or create new agent for each session
def create_business_agent():
    agent = ReactAgent()
    agent.register_tool(CalculatorTool())
    agent.register_tool(ProductSearchTool())
    return agent
```

## 🧪 Testing Your Implementation

### Unit Testing Example

```python
import unittest
from togai_react import ReactAgent
from togai_react.tools.basic import CalculatorTool

class TestTogaiAgent(unittest.TestCase):
    def setUp(self):
        self.agent = ReactAgent()
        self.agent.register_tool(CalculatorTool())
    
    def test_tool_registration(self):
        tools = self.agent.list_tools()
        self.assertEqual(len(tools), 1)
        self.assertEqual(tools[0].name, "calculate")
    
    def test_calculator_tool(self):
        calc = CalculatorTool()
        result = calc.execute("2 + 2")
        self.assertEqual(result.content, "4")
    
    def test_agent_reset(self):
        self.agent.reset()
        self.assertEqual(len(self.agent.list_tools()), 0)

if __name__ == '__main__':
    unittest.main()
```

## 🔍 Debugging

### Enable Logging

```python
import logging

# Enable debug logging
logging.basicConfig(level=logging.DEBUG)

# Now you'll see detailed logs
agent = ReactAgent()
agent.register_tool(CalculatorTool())
```

### Inspect Tool Results

```python
from togai_react.tools.basic import CalculatorTool

calc = CalculatorTool()
result = calc.execute("2 + 2")

print(f"Content: {result.content}")
print(f"Metadata: {result.metadata}")
print(f"Type: {type(result)}")
```

## 📈 Production Deployment

### Production Checklist

- [ ] Set up proper error handling
- [ ] Configure logging
- [ ] Secure API key storage
- [ ] Implement rate limiting
- [ ] Monitor tool performance
- [ ] Set up backup/recovery

### Example Production Setup

```python
import logging
import os
from togai_react import ReactAgent
from togai_react.tools.business import ProductSearchTool

# Configure production logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('agent.log'),
        logging.StreamHandler()
    ]
)

def create_production_agent():
    """Create a production-ready agent."""
    try:
        # Validate environment
        if not os.getenv('OPENAI_API_KEY'):
            raise ValueError("OPENAI_API_KEY not set")
        
        # Create agent
        from openai import OpenAI
        client = OpenAI()
        agent = ReactAgent(client)
        
        # Register tools
        agent.register_tool(ProductSearchTool())
        
        logging.info("Production agent created successfully")
        return agent
        
    except Exception as e:
        logging.error(f"Failed to create agent: {e}")
        raise

# Usage
try:
    agent = create_production_agent()
    # Use agent...
except Exception as e:
    print(f"Production setup failed: {e}")
```

---

## 📚 Next Steps

- **Explore Examples**: Check the `examples/` folder for more use cases
- **Build Custom Tools**: Create tools specific to your business needs
- **Integration**: Integrate with your existing systems
- **Scale Up**: Consider performance optimization for production use

For more advanced features and API reference, see the package documentation.
