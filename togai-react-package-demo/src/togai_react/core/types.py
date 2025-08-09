"""Core types and data structures for the ReAct agent framework."""

from dataclasses import dataclass
from typing import Any, Optional
from abc import ABC, abstractmethod


@dataclass
class ToolResult:
    """Structured result from tool execution."""

    success: bool
    result: Optional[Any] = None
    error_message: Optional[str] = None

    def __str__(self) -> str:
        if self.success:
            return str(self.result)
        else:
            return f"Error: {self.error_message}"


class Tool(ABC):
    """Abstract base class for all ReAct agent tools."""

    @property
    @abstractmethod
    def name(self) -> str:
        """Tool name used in actions."""
        pass

    @property
    @abstractmethod
    def description(self) -> str:
        """Description for the agent prompt."""
        pass

    @abstractmethod
    def execute(self, input_str: str) -> ToolResult:
        """Execute the tool with given input."""
        pass
