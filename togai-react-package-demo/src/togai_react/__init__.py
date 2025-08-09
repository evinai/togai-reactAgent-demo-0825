"""
Togai ReAct Agent - A modular implementation of ReAct (Reasoning + Acting) agents.

This package provides a flexible framework for building AI agents that can:
- Reason through problems step by step
- Use tools to gather information and perform actions
- Integrate with various business systems and APIs
"""

from .core.agent import ReactAgent
from .core.types import Tool, ToolResult
from .tools.basic import CalculatorTool, WebSearchTool, TextProcessorTool
from .tools.business import ProductSearchTool, CustomerAnalyticsTool, SalesAnalyticsTool

__version__ = "0.1.0"
__all__ = [
    "ReactAgent",
    "Tool",
    "ToolResult",
    "CalculatorTool",
    "WebSearchTool",
    "TextProcessorTool",
    "ProductSearchTool",
    "CustomerAnalyticsTool",
    "SalesAnalyticsTool",
]
