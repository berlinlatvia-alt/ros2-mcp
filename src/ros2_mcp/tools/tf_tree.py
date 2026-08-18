"""
TF Tree tool for ros2-mcp.
Provides mock TF tree functionality returning map→odom→base_link.
"""
from typing import Any, Dict, List
from mcp.types import Tool


def get_tf_tree_tool() -> Tool:
    """Return the TF tree tool definition."""
    return Tool(
        name="get_tf_tree",
        description="Get the TF tree structure (mock: map→odom→base_link)",
        inputSchema={
            "type": "object",
            "properties": {},
            "additionalProperties": False,
        },
    )


def get_mock_tf_tree() -> Dict[str, Any]:
    """Return mock TF tree structure."""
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


def format_tf_tree(tree: Dict[str, Any]) -> str:
    """Format TF tree as a readable string."""
    lines = ["TF Tree:"]
    for frame in tree["frames"]:
        parent = frame["parent_id"] or "(root)"
        children = ", ".join(frame["children"]) if frame["children"] else "(leaf)"
        lines.append(f"  {frame['frame_id']}: parent={parent}, children=[{children}]")
    return "\n".join(lines)


def handle_get_tf_tree(args: Dict[str, Any]) -> Dict[str, Any]:
    """Handle get_tf_tree tool call."""
    tree = get_mock_tf_tree()
    return {
        "content": [
            {
                "type": "text",
                "text": format_tf_tree(tree)
            }
        ]
    }
