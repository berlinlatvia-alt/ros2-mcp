"""TF tools for ros2-mcp MCP server."""

from typing import Any, Dict
from mcp.types import Tool
from ros2_mcp.mock.tf_tree import get_tf_tree, get_tf_tree_string


def get_tf_tools() -> list[Tool]:
    """Return list of TF-related tools."""
    return [
        Tool(
            name="get_tf_tree",
            description="Get the mock TF tree structure (map -> odom -> base_link)",
            inputSchema={
                "type": "object",
                "properties": {},
                "required": []
            }
        ),
        Tool(
            name="get_tf_tree_string",
            description="Get the mock TF tree as a formatted string",
            inputSchema={
                "type": "object",
                "properties": {},
                "required": []
            }
        )
    ]


def handle_tf_tool(name: str, arguments: Dict[str, Any]) -> Dict[str, Any]:
    """Handle TF tool calls."""
    if name == "get_tf_tree":
        return get_tf_tree()
    elif name == "get_tf_tree_string":
        return {"content": [{"type": "text", "text": get_tf_tree_string()}]}
    else:
        raise ValueError(f"Unknown TF tool: {name}")
