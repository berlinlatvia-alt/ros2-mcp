"""
TF Tree tool for ros2-mcp.
Provides mock TF tree functionality returning map→odom→base_link.
"""
from typing import Dict, List, Any
from mcp.types import Tool


def get_tf_tree_tool() -> Tool:
    """Return the TF tree tool definition."""
    return Tool(
        name="get_tf_tree",
        description="Get the ROS2 TF (transform) tree structure",
        inputSchema={
            "type": "object",
            "properties": {},
            "additionalProperties": False
        }
    )


def get_mock_tf_tree() -> Dict[str, Any]:
    """
    Return a mock TF tree structure.
    Returns map → odom → base_link hierarchy.
    """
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
        ],
        "root": "map"
    }


def format_tf_tree(tree: Dict[str, Any]) -> str:
    """Format TF tree as a human-readable string."""
    lines = ["TF Tree:", "  map"]
    lines.append("  └── odom")
    lines.append("      └── base_link")
    return "\n".join(lines)


def handle_get_tf_tree(args: Dict[str, Any]) -> Dict[str, Any]:
    """Handle the get_tf_tree tool call."""
    tree = get_mock_tf_tree()
    return {
        "content": [
            {
                "type": "text",
                "text": format_tf_tree(tree)
            }
        ],
        "structured_content": tree
    }
