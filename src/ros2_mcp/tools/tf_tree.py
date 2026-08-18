"""TF Tree tool for ros2-mcp."""

from typing import Any, Dict, List
from mcp.types import Tool


def get_tf_tree_tool() -> Tool:
    """Return the TF tree tool definition."""
    return Tool(
        name="get_tf_tree",
        description="Get the ROS2 TF tree structure",
        inputSchema={
            "type": "object",
            "properties": {},
            "required": [],
        },
    )


async def handle_get_tf_tree() -> Dict[str, Any]:
    """Handle the get_tf_tree tool call."""
    # Return a mock TF tree: map -> odom -> base_link
    return {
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
