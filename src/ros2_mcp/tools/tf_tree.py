"""
TF Tree MCP tool for ros2-mcp.
Provides the ros2_tf_tree tool to inspect the TF tree.
"""
from typing import Any, Dict
from mcp.types import Tool
from ros2_mcp.mock.tf_tree import get_mock_tf_tree


TF_TREE_TOOL = Tool(
    name="ros2_tf_tree",
    description="Get the ROS2 TF tree structure. Returns map->odom->base_link in mock mode.",
    inputSchema={
        "type": "object",
        "properties": {},
        "additionalProperties": False,
    },
)


async def handle_tf_tree(arguments: Dict[str, Any]) -> Dict[str, Any]:
    """Handle the ros2_tf_tree tool call."""
    tf_tree = get_mock_tf_tree()
    tree = tf_tree.get_tree()
    transforms = tf_tree.get_transforms()
    
    return {
        "content": [
            {
                "type": "text",
                "text": f"TF Tree:\n{tree}\n\nTransforms:\n{transforms}",
            }
        ],
        "structuredContent": {
            "tree": tree,
            "transforms": transforms,
        },
    }
