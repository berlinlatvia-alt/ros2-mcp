"""Tests for the TF Tree tool."""

import pytest
from ros2_mcp.tools.tf_tree import TFTreeTool


class TestTFTreeTool:
    """Test cases for TFTreeTool."""

    @pytest.fixture
    def tool(self) -> TFTreeTool:
        """Create a TFTreeTool instance."""
        return TFTreeTool()

    @pytest.mark.asyncio
    async def test_get_tf_tree_returns_map_odom_base_link(self, tool: TFTreeTool) -> None:
        """Test that the TF tree returns map->odom->base_link structure."""
        result = await tool.execute({})
        
        assert len(result) == 1
        assert result[0].type == "text"
        
        # Parse the result text to verify structure
        import ast
        tf_tree = ast.literal_eval(result[0].text)
        
        # Verify frames
        assert "frames" in tf_tree
        assert len(tf_tree["frames"]) == 3
        
        frame_ids = [f["frame_id"] for f in tf_tree["frames"]]
        assert "map" in frame_ids
        assert "odom" in frame_ids
        assert "base_link" in frame_ids
        
        # Verify parent-child relationships
        map_frame = next(f for f in tf_tree["frames"] if f["frame_id"] == "map")
        assert map_frame["parent_id"] is None
        assert map_frame["children"] == ["odom"]
        
        odom_frame = next(f for f in tf_tree["frames"] if f["frame_id"] == "odom")
        assert odom_frame["parent_id"] == "map"
        assert odom_frame["children"] == ["base_link"]
        
        base_link_frame = next(f for f in tf_tree["frames"] if f["frame_id"] == "base_link")
        assert base_link_frame["parent_id"] == "odom"
        assert base_link_frame["children"] == []
        
        # Verify edges
        assert "edges" in tf_tree
        assert len(tf_tree["edges"]) == 2
        assert {"parent": "map", "child": "odom"} in tf_tree["edges"]
        assert {"parent": "odom", "child": "base_link"} in tf_tree["edges"]

    def test_tool_metadata(self, tool: TFTreeTool) -> None:
        """Test tool metadata."""
        assert tool.name == "get_tf_tree"
        assert "transform tree" in tool.description.lower()
        assert tool.input_schema == {
            "type": "object",
            "properties": {},
            "required": [],
        }
