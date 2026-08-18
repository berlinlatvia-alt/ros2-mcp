"""
Tests for the mock TF tree implementation.
"""
import pytest
from ros2_mcp.mock.tf_tree import MockTFTree, get_mock_tf_tree
from ros2_mcp.tools.tf_tree import handle_tf_tree, TF_TREE_TOOL


class TestMockTFTree:
    """Tests for the MockTFTree class."""
    
    def test_default_tree_structure(self):
        """Test that the default tree has map->odom->base_link."""
        tf_tree = MockTFTree()
        tree = tf_tree.get_tree()
        
        assert tree["frame"] == "map"
        assert len(tree["children"]) == 1
        assert tree["children"][0]["frame"] == "odom"
        assert len(tree["children"][0]["children"]) == 1
        assert tree["children"][0]["children"][0]["frame"] == "base_link"
    
    def test_get_transforms(self):
        """Test getting flat list of transforms."""
        tf_tree = MockTFTree()
        transforms = tf_tree.get_transforms()
        
        assert len(transforms) == 2
        assert transforms[0]["parent"] == "map"
        assert transforms[0]["child"] == "odom"
        assert transforms[1]["parent"] == "odom"
        assert transforms[1]["child"] == "base_link"
    
    def test_get_chain_map_to_base_link(self):
        """Test getting chain from map to base_link."""
        tf_tree = MockTFTree()
        chain = tf_tree.get_chain("base_link", "map")
        
        assert chain == ["map", "odom", "base_link"]
    
    def test_get_chain_base_link_to_map(self):
        """Test getting chain from base_link to map."""
        tf_tree = MockTFTree()
        chain = tf_tree.get_chain("map", "base_link")
        
        assert chain == ["base_link", "odom", "map"]
    
    def test_get_chain_same_frame(self):
        """Test getting chain from a frame to itself."""
        tf_tree = MockTFTree()
        chain = tf_tree.get_chain("odom", "odom")
        
        assert chain == ["odom"]
    
    def test_get_chain_nonexistent(self):
        """Test getting chain with nonexistent frame returns None."""
        tf_tree = MockTFTree()
        chain = tf_tree.get_chain("nonexistent", "map")
        
        assert chain is None


class TestTFTreeTool:
    """Tests for the ros2_tf_tree MCP tool."""
    
    def test_tool_definition(self):
        """Test that the tool is properly defined."""
        assert TF_TREE_TOOL.name == "ros2_tf_tree"
        assert "TF tree" in TF_TREE_TOOL.description
        assert TF_TREE_TOOL.inputSchema["type"] == "object"
    
    @pytest.mark.asyncio
    async def test_handle_tf_tree(self):
        """Test handling the tf_tree tool call."""
        result = await handle_tf_tree({})
        
        assert "content" in result
        assert len(result["content"]) == 1
        assert result["content"][0]["type"] == "text"
        assert "map" in result["content"][0]["text"]
        assert "odom" in result["content"][0]["text"]
        assert "base_link" in result["content"][0]["text"]
        
        # Check structured content
        assert "structuredContent" in result
        structured = result["structuredContent"]
        assert "tree" in structured
        assert "transforms" in structured
        assert structured["tree"]["frame"] == "map"
        assert len(structured["transforms"]) == 2


class TestGlobalMockTFTree:
    """Tests for the global mock TF tree singleton."""
    
    def test_singleton(self):
        """Test that get_mock_tf_tree returns the same instance."""
        # Reset global for test
        import ros2_mcp.mock.tf_tree as tf_module
        tf_module._mock_tf_tree = None
        
        tree1 = get_mock_tf_tree()
        tree2 = get_mock_tf_tree()
        
        assert tree1 is tree2
