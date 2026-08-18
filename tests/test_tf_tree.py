"""Tests for the TF tree tool."""

import pytest
from ros2_mcp.tools.tf_tree import get_tf_tree_tool, handle_tf_tree
from ros2_mcp.backends.mock_backend import MockROS2Backend


class TestTFTreeTool:
    """Test cases for the TF tree tool."""

    def test_tool_definition(self):
        """Test that the tool definition is correct."""
        tool = get_tf_tree_tool()
        assert tool.name == "ros2_tf_tree"
        assert "TF tree" in tool.description
        assert tool.inputSchema == {
            "type": "object",
            "properties": {},
            "required": [],
        }

    @pytest.mark.asyncio
    async def test_handle_tf_tree_returns_map_odom_base_link(self):
        """Test that the TF tree returns map -> odom -> base_link."""
        backend = MockROS2Backend()
        result = await handle_tf_tree(backend, {})
        
        assert "content" in result
        assert len(result["content"]) == 1
        assert result["content"][0]["type"] == "text"
        
        text = result["content"][0]["text"]
        assert "map" in text
        assert "odom" in text
        assert "base_link" in text
        assert "frames" in text
        assert "edges" in text

    @pytest.mark.asyncio
    async def test_tf_tree_structure(self):
        """Test the TF tree has correct structure."""
        backend = MockROS2Backend()
        result = await handle_tf_tree(backend, {})
        
        text = result["content"][0]["text"]
        # Verify the structure contains the expected frames and edges
        assert "'frame_id': 'map'" in text or '"frame_id": "map"' in text
        assert "'frame_id': 'odom'" in text or '"frame_id": "odom"' in text
        assert "'frame_id': 'base_link'" in text or '"frame_id": "base_link"' in text
        assert "'parent': 'map', 'child': 'odom'" in text or '"parent": "map", "child": "odom"' in text
        assert "'parent': 'odom', 'child': 'base_link'" in text or '"parent": "odom", "child": "base_link"' in text
