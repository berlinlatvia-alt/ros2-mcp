from typing import Any, Dict
from mcp.types import Tool, TextContent
from ros2_mcp.mock.tf_tree import create_default_tf_tree, MockTFTreeGenerator


def get_tf_tree_tool() -> Tool:
    """Returns the TF tree tool definition."""
    return Tool(
        name="ros2_tf_tree",
        description="Get the ROS2 TF (transform) tree structure. In mock mode, returns a default map->odom->base_link tree.",
        inputSchema={
            "type": "object",
            "properties": {},
            "required": []
        }
    )


def get_tf_tree_tools() -> list[Tool]:
    """Returns all TF-related tools."""
    return [get_tf_tree_tool()]


async def handle_ros2_tf_tree(arguments: Dict[str, Any], mock_generator: Optional[MockTFTreeGenerator] = None) -> list[TextContent]:
    """Handles the ros2_tf_tree tool call."""
    if mock_generator is None:
        mock_generator = create_default_tf_tree()
    
    tree_yaml = mock_generator.to_yaml_string()
    
    return [
        TextContent(
            type="text",
            text=f"TF Tree:\n{tree_yaml}"
        )
    ]
