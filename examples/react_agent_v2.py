"""
Enhanced ReAct Agent Implementation
===================================

A clean, modular, and extensible implementation of a ReAct (Reasoning and Acting) agent.
This agent follows the pattern: Thought -> Action -> Observation -> ... -> Answer

Features:
- Modular tool registration system
- Better error handling and validation
- Cleaner prompt templates
- Structured conversation history
- Easy-to-extend tool framework
"""

import re
import json
import logging
from typing import Dict, Callable, Any, Optional, List, Tuple
from dataclasses import dataclass
from abc import ABC, abstractmethod

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@dataclass
class ToolResult:
    """Structured result from tool execution"""

    success: bool
    result: Any
    error_message: Optional[str] = None


class Tool(ABC):
    """Abstract base class for tools"""

    @property
    @abstractmethod
    def name(self) -> str:
        """Tool name used in actions"""
        pass

    @property
    @abstractmethod
    def description(self) -> str:
        """Description for the agent prompt"""
        pass

    @abstractmethod
    def execute(self, input_str: str) -> ToolResult:
        """Execute the tool with given input"""
        pass


class ReactAgent:
    """
    Enhanced ReAct Agent with modular tool system
    """

    def __init__(self, client, model: str = "gpt-4o-mini", temperature: float = 0):
        self.client = client
        self.model = model
        self.temperature = temperature
        self.tools: Dict[str, Tool] = {}
        self.conversation_history: List[Dict[str, str]] = []
        self.action_pattern = re.compile(r"^Action:\s*(\w+):\s*(.*)$", re.MULTILINE)

    def register_tool(self, tool: Tool) -> None:
        """Register a tool with the agent"""
        self.tools[tool.name] = tool
        logger.info(f"Registered tool: {tool.name}")

    def _build_system_prompt(self) -> str:
        """Build the system prompt with available tools"""
        tools_description = "\n\n".join(
            [f"{tool.name}:\n{tool.description}" for tool in self.tools.values()]
        )

        return f"""
You are a helpful AI assistant that follows the ReAct (Reasoning and Acting) pattern.

You operate in a loop of Thought, Action, PAUSE, Observation until you reach a final Answer.

Instructions:
1. Use Thought to reason about the question and plan your next action
2. Use Action to execute one of your available tools
3. Wait for Observation (the result of your action)
4. Continue this loop until you can provide a final Answer

Your available tools are:

{tools_description}

Format your responses exactly like this:

Thought: [Your reasoning about what to do next]
Action: [tool_name]: [input_for_tool]
PAUSE

Or when you have enough information:

Thought: [Your final reasoning]
Answer: [Your final answer]

Example:
Thought: I need to look up information about Python programming.
Action: wikipedia: Python programming language
PAUSE

Always be explicit about your thoughts and reasoning process.
""".strip()

    def _parse_action(self, response: str) -> Optional[Tuple[str, str]]:
        """Parse action from agent response"""
        matches = self.action_pattern.findall(response)
        if matches:
            action_name, action_input = matches[0]
            return action_name.strip(), action_input.strip()
        return None

    def _execute_tool(self, tool_name: str, input_str: str) -> ToolResult:
        """Execute a tool safely"""
        if tool_name not in self.tools:
            return ToolResult(
                success=False,
                result=None,
                error_message=f"Unknown tool: {tool_name}. Available tools: {list(self.tools.keys())}",
            )

        try:
            return self.tools[tool_name].execute(input_str)
        except Exception as e:
            logger.error(f"Error executing tool {tool_name}: {e}")
            return ToolResult(
                success=False,
                result=None,
                error_message=f"Tool execution error: {str(e)}",
            )

    def _get_completion(self, messages: List[Dict[str, str]]) -> str:
        """Get completion from the language model"""
        try:
            completion = self.client.chat.completions.create(
                model=self.model, temperature=self.temperature, messages=messages
            )
            return completion.choices[0].message.content
        except Exception as e:
            logger.error(f"Error getting completion: {e}")
            raise

    def query(self, question: str, max_turns: int = 10, verbose: bool = True) -> str:
        """
        Process a query using the ReAct pattern

        Args:
            question: The question to answer
            max_turns: Maximum number of reasoning turns
            verbose: Whether to print intermediate steps

        Returns:
            The final answer
        """
        if not self.tools:
            raise ValueError("No tools registered. Please register at least one tool.")

        # Initialize conversation
        messages = [
            {"role": "system", "content": self._build_system_prompt()},
            {"role": "user", "content": question},
        ]

        turn_count = 0

        if verbose:
            print(f"🤔 Question: {question}")
            print("=" * 50)

        while turn_count < max_turns:
            turn_count += 1

            # Get agent response
            response = self._get_completion(messages)
            messages.append({"role": "assistant", "content": response})

            if verbose:
                print(f"\n🤖 Agent Response (Turn {turn_count}):")
                print(response)

            # Check if we have a final answer
            if "Answer:" in response:
                # Extract the answer
                answer_start = response.find("Answer:")
                answer = response[answer_start + 7 :].strip()

                if verbose:
                    print(f"\n✅ Final Answer: {answer}")

                return answer

            # Parse and execute action
            action_result = self._parse_action(response)
            if action_result:
                tool_name, tool_input = action_result

                if verbose:
                    print(f"\n🔧 Executing: {tool_name}({tool_input})")

                # Execute the tool
                result = self._execute_tool(tool_name, tool_input)

                if result.success:
                    observation = f"Observation: {result.result}"
                    if verbose:
                        print(f"✅ {observation}")
                else:
                    observation = f"Error: {result.error_message}"
                    if verbose:
                        print(f"❌ {observation}")

                # Add observation to conversation
                messages.append({"role": "user", "content": observation})
            else:
                if verbose:
                    print("⚠️  No valid action found in response")
                break

        # If we reach max turns without an answer
        final_response = f"Reached maximum turns ({max_turns}) without a definitive answer. Last response: {response}"
        if verbose:
            print(f"\n⏰ {final_response}")

        return final_response

    def reset(self):
        """Reset the conversation history"""
        self.conversation_history.clear()


# Example Tool Implementations
# ============================


class CalculatorTool(Tool):
    """Safe calculator tool using eval with restricted globals"""

    @property
    def name(self) -> str:
        return "calculate"

    @property
    def description(self) -> str:
        return """e.g. calculate: 4 * 7 / 3
Performs mathematical calculations. Supports basic arithmetic operations (+, -, *, /, **, %), 
common math functions (sin, cos, tan, log, sqrt, etc.), and constants (pi, e).
Use Python syntax for calculations."""

    def execute(self, input_str: str) -> ToolResult:
        try:
            # Safe evaluation with limited globals
            import math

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
                "sin": math.sin,
                "cos": math.cos,
                "tan": math.tan,
                "sqrt": math.sqrt,
                "log": math.log,
                "log10": math.log10,
                "exp": math.exp,
                "floor": math.floor,
                "ceil": math.ceil,
            }

            result = eval(input_str, allowed_globals, {})
            return ToolResult(success=True, result=result)

        except Exception as e:
            return ToolResult(
                success=False, result=None, error_message=f"Calculation error: {str(e)}"
            )


class WikipediaTool(Tool):
    """Wikipedia search tool using the Wikipedia API"""

    @property
    def name(self) -> str:
        return "wikipedia"

    @property
    def description(self) -> str:
        return """e.g. wikipedia: Python programming
Searches Wikipedia and returns a summary of the topic.
Use this tool to get factual information about people, places, concepts, events, etc."""

    def execute(self, input_str: str) -> ToolResult:
        try:
            import httpx

            response = httpx.get(
                "https://en.wikipedia.org/w/api.php",
                params={
                    "action": "query",
                    "list": "search",
                    "srsearch": input_str,
                    "format": "json",
                    "srlimit": 1,
                },
                timeout=10.0,
            )

            response.raise_for_status()
            data = response.json()

            results = data.get("query", {}).get("search", [])
            if not results:
                return ToolResult(
                    success=False,
                    result=None,
                    error_message=f"No Wikipedia results found for: {input_str}",
                )

            # Get the snippet and clean it up
            snippet = results[0]["snippet"]
            # Remove HTML tags
            import re

            clean_snippet = re.sub(r"<[^>]+>", "", snippet)

            return ToolResult(success=True, result=clean_snippet)

        except Exception as e:
            return ToolResult(
                success=False,
                result=None,
                error_message=f"Wikipedia search error: {str(e)}",
            )


class WebSearchTool(Tool):
    """Simple web search tool (placeholder - would need actual search API)"""

    @property
    def name(self) -> str:
        return "web_search"

    @property
    def description(self) -> str:
        return """e.g. web_search: latest news about AI
Searches the web for current information. Use this for recent events, 
current news, or information not available in Wikipedia."""

    def execute(self, input_str: str) -> ToolResult:
        # This is a placeholder implementation
        # In a real scenario, you'd integrate with a search API like Google, Bing, or DuckDuckGo
        return ToolResult(
            success=False,
            result=None,
            error_message="Web search tool not implemented. This is a placeholder for demonstration.",
        )


class FileSystemTool(Tool):
    """Safe file system operations tool"""

    @property
    def name(self) -> str:
        return "list_files"

    @property
    def description(self) -> str:
        return """e.g. list_files: /path/to/directory
Lists files and directories in the specified path. 
Use this to explore the file system structure."""

    def execute(self, input_str: str) -> ToolResult:
        try:
            import os

            path = input_str.strip()
            if not os.path.exists(path):
                return ToolResult(
                    success=False,
                    result=None,
                    error_message=f"Path does not exist: {path}",
                )

            if os.path.isfile(path):
                return ToolResult(success=True, result=f"'{path}' is a file")

            items = []
            for item in sorted(os.listdir(path)):
                item_path = os.path.join(path, item)
                if os.path.isdir(item_path):
                    items.append(f"📁 {item}/")
                else:
                    items.append(f"📄 {item}")

            result = f"Contents of '{path}':\n" + "\n".join(items)
            return ToolResult(success=True, result=result)

        except Exception as e:
            return ToolResult(
                success=False, result=None, error_message=f"File system error: {str(e)}"
            )


# Example usage function
def create_example_agent(client) -> ReactAgent:
    """Create an agent with example tools"""
    agent = ReactAgent(client)

    # Register tools
    agent.register_tool(CalculatorTool())
    agent.register_tool(WikipediaTool())
    agent.register_tool(FileSystemTool())
    # agent.register_tool(WebSearchTool())  # Placeholder

    return agent


if __name__ == "__main__":
    # Example usage (requires OpenAI client setup)
    from openai import OpenAI
    from dotenv import load_dotenv

    load_dotenv()
    client = OpenAI()

    # Create agent with tools
    agent = create_example_agent(client)

    # Example queries
    test_queries = [
        "What is 15 * 24 + 7?",
        "What is LangChain?",
        "Calculate the area of a circle with radius 5 (use pi = 3.14159)",
        "List the files in the current directory",
    ]

    for query in test_queries:
        print(f"\n{'='*60}")
        print(f"Testing query: {query}")
        print("=" * 60)

        try:
            answer = agent.query(query, verbose=True)
            print(f"\n🎯 Final Result: {answer}")
        except Exception as e:
            print(f"❌ Error: {e}")

        agent.reset()
        input("\nPress Enter to continue to next query...")
