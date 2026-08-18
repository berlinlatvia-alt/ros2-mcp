"""TF Tree tool for ros2-mcp."""

from typing import Any, Dict, List
from mcp.types import Tool

from ros2_mcp.backends.mock_backend import MockROS2Backend


def get_tf_tree_tool() -> Tool:
    """Return the TF tree tool definition."""
    return Tool(
        name="ros2_tf_tree",
        description="Get the TF tree structure (mock: map -> odom -> base_link)",
        inputSchema={
            "type": "object",
            "properties": {},
            "required": [],
        },
    )


async def handle_tf_tree(
    backend: MockROS2Backend, arguments: Dict[str, Any]
) -> Dict[str, Any]:
    """Handle the TF tree tool call."""
    # Return the mock TF tree: map -> odom -> base_link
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
    return {
        "content": [
            {
                "type": "text",
                "text": str(tf_tree)
            }
        ]
    }
