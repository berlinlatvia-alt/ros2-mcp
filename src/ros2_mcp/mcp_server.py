"""
MCP Server for ros2-mcp.
Registers all available tools and handles tool calls.
"""
import json
import os
from typing import Any, Dict, List

from mcp import Server
from mcp.types import Tool, TextContent

from ros2_mcp.tools.tf_tree import get_tf_tree_tool, handle_get_tf_tree
from ros2_mcp.tools.cmd_vel import get_cmd_vel_tool, handle_publish_cmd_vel
from ros2_mcp.tools.pose import get_pose_tool, handle_get_pose


class ROS2MCPServer:
    """MCP Server for ROS2 interaction."""

    def __init__(self):
        self.server = Server("ros2-mcp")
        self._register_tools()
        self._register_handlers()

    def _register_tools(self) -> None:
        """Register all available tools."""
        self.tools = [
            get_tf_tree_tool(),
            get_cmd_vel_tool(),
            get_pose_tool(),
        ]

    def _register_handlers(self) -> None:
        """Register tool call handlers."""

        @self.server.list_tools()
        async def list_tools() -> List[Tool]:
            return self.tools

        @self.server.call_tool()
        async def call_tool(name: str, arguments: Dict[str, Any]) -> List[TextContent]:
            if name == "get_tf_tree":
                result = handle_get_tf_tree(arguments)
                return [TextContent(type="text", text=result["content"][0]["text"])]
            elif name == "publish_cmd_vel":
                result = handle_publish_cmd_vel(arguments)
                return [TextContent(type="text", text=result["content"][0]["text"])]
            elif name == "get_pose":
                result = handle_get_pose(arguments)
                return [TextContent(type="text", text=result["content"][0]["text"])]
            else:
                raise ValueError(f"Unknown tool: {name}")

    def get_server(self) -> Server:
        """Get the MCP server instance."""
        return self.server
