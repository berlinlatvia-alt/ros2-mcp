"""TF Tree tool for ros2-mcp."""

from typing import Any, Dict, List
from mcp.types import TextContent

from ros2_mcp.tools.base import Tool


class TFTreeTool(Tool):
    """Tool to get the TF tree structure."""

    name = "get_tf_tree"
    description = "Get the transform tree (TF tree) showing frame relationships"
    input_schema = {
        "type": "object",
        "properties": {},
        "required": [],
    }

    async def execute(self, arguments: Dict[str, Any]) -> List[TextContent]:
        """Execute the TF tree tool."""
        # In mock mode, return a simple map -> odom -> base_link tree
        tf_tree = {
            "frames": [
                {
                    "frame_id": "map",
                    "parent_id": None,
                    "children": ["odom"]
                },
                {
                    "frame_id": "odom",
                    "parent_id": "map",
                    "children": ["base_link"]
                },
                {
                    "frame_id": "base_link",
                    "parent_id": "odom",
                    "children": []
                }
            ],
            "edges": [
                {"parent": "map", "child": "odom"},
                {"parent": "odom", "child": "base_link"}
            ]
        }
        return [TextContent(type="text", text=str(tf_tree))]
