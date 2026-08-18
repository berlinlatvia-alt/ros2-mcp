"""Tests for TF tree tool."""

import pytest
from src.ros2_mcp.tools.tf_tree import get_tf_tree_tool, handle_get_tf_tree
from src.ros2_mcp.mock_backend import MockROS2Backend


class TestTFTreeTool:
    """Tests for the TF tree tool."""

    def test_tool_definition(self):
        """Test that the tool is defined correctly."""
        tool = get_tf_tree_tool()
        assert tool.name == "get_tf_tree"
        assert tool.description == "Get the ROS2 TF tree structure"
        assert tool.inputSchema == {
            "type": "object",
            "properties": {},
            "required": [],
        }

    @pytest.mark.asyncio
    async def test_handle_get_tf_tree(self):
        """Test handling the get_tf_tree tool call."""
        result = await handle_get_tf_tree()
        
        assert "frames" in result
        assert "edges" in result
        assert len(result["frames"]) == 3
        assert len(result["edges"]) == 2
        
        # Check frame structure
        frame_ids = {f["frame_id"] for f in result["frames"]}
        assert frame_ids == {"map", "odom", "base_link"}
        
        # Check edges
        edges = result["edges"]
        assert {"parent": "map", "child": "odom"} in edges
        assert {"parent": "odom", "child": "base_link"} in edges


class TestMockBackend:
    """Tests for the mock backend."""

    def test_get_tf_tree(self):
        """Test getting TF tree from mock backend."""
        backend = MockROS2Backend()
        tf_tree = backend.get_tf_tree()
        
        assert "frames" in tf_tree
        assert "edges" in tf_tree
        assert len(tf_tree["frames"]) == 3
        assert len(tf_tree["edges"]) == 2
