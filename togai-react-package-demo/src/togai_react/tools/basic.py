"""
Basic tools for the Togai ReAct Agent.
Contains fundamental tools like calculator, web search, etc.
"""

import re
import math
import httpx
from typing import Any

from ..core.types import Tool, ToolResult


class CalculatorTool(Tool):
    """Safe calculator tool for mathematical computations."""

    @property
    def name(self) -> str:
        return "calculate"

    @property
    def description(self) -> str:
        return """e.g. calculate: 1000 * 0.05 * 3
Performs mathematical calculations. Supports basic arithmetic, percentages, 
and common math functions like sqrt, log, etc."""

    def execute(self, input_str: str) -> ToolResult:
        try:
            # Safe evaluation with limited globals
            allowed_globals = {
                "__builtins__": {},
                "abs": abs,
                "round": round,
                "min": min,
                "max": max,
                "sum": sum,
                "pow": pow,
                "math": math,
                "pi": math.pi,
                "e": math.e,
                "sqrt": math.sqrt,
                "log": math.log,
                "sin": math.sin,
                "cos": math.cos,
                "tan": math.tan,
            }

            # Clean the input string
            calculation = input_str.strip()

            # Basic safety checks
            dangerous_patterns = ["import", "exec", "eval", "open", "file", "__"]
            if any(pattern in calculation.lower() for pattern in dangerous_patterns):
                return ToolResult(
                    success=False,
                    error_message="Unsafe calculation expression detected",
                )

            result = eval(calculation, allowed_globals, {})
            return ToolResult(success=True, result=result)

        except Exception as e:
            return ToolResult(
                success=False, error_message=f"Calculation error: {str(e)}"
            )


class WebSearchTool(Tool):
    """Web search tool using httpx for basic searches."""

    @property
    def name(self) -> str:
        return "web_search"

    @property
    def description(self) -> str:
        return """e.g. web_search: latest AI developments
Searches the web for current information. Returns relevant search results 
and summaries for the given query."""

    def execute(self, input_str: str) -> ToolResult:
        try:
            query = input_str.strip()

            # For demo purposes, return a simulated search result
            # In production, you would integrate with actual search APIs
            result = {
                "query": query,
                "status": "simulated_search",
                "message": "This is a simulated search result. In production, "
                "integrate with Google Search API, SerpAPI, or similar services.",
                "search_results": [
                    {
                        "title": f"Search results for: {query}",
                        "snippet": "Relevant information would appear here from actual search APIs",
                        "url": "https://example.com/search-result",
                    }
                ],
                "note": "To enable real web search, integrate with SerpAPI or Google Custom Search",
            }

            return ToolResult(success=True, result=result)

        except Exception as e:
            return ToolResult(
                success=False, error_message=f"Web search error: {str(e)}"
            )


class TextProcessorTool(Tool):
    """Tool for text processing operations."""

    @property
    def name(self) -> str:
        return "text_processor"

    @property
    def description(self) -> str:
        return """e.g. text_processor: count_words Hello world example
Processes text for various operations like word counting, 
text analysis, formatting, etc."""

    def execute(self, input_str: str) -> ToolResult:
        try:
            parts = input_str.strip().split(":", 1)
            if len(parts) != 2:
                return ToolResult(
                    success=False,
                    error_message="Format: operation:text (e.g., count_words:hello world)",
                )

            operation, text = parts[0].strip(), parts[1].strip()

            if operation == "count_words":
                word_count = len(text.split())
                char_count = len(text)
                result = {
                    "operation": "word_count",
                    "text": text,
                    "word_count": word_count,
                    "character_count": char_count,
                    "character_count_no_spaces": len(text.replace(" ", "")),
                }
            elif operation == "uppercase":
                result = {
                    "operation": "uppercase",
                    "original": text,
                    "result": text.upper(),
                }
            elif operation == "lowercase":
                result = {
                    "operation": "lowercase",
                    "original": text,
                    "result": text.lower(),
                }
            elif operation == "reverse":
                result = {
                    "operation": "reverse",
                    "original": text,
                    "result": text[::-1],
                }
            else:
                return ToolResult(
                    success=False,
                    error_message=f"Unknown operation: {operation}. "
                    "Available: count_words, uppercase, lowercase, reverse",
                )

            return ToolResult(success=True, result=result)

        except Exception as e:
            return ToolResult(
                success=False, error_message=f"Text processing error: {str(e)}"
            )
