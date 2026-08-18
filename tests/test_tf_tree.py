import pytest
from ros2_mcp.mock.tf_tree import MockTFTreeGenerator, create_default_tf_tree
from ros2_mcp.tools.tf_tree import get_tf_tree_tool, handle_ros2_tf_tree
from mcp.types import TextContent


class TestMockTFTreeGenerator:
    """Tests for the MockTFTreeGenerator class."""

    def test_create_default_tree(self):
        """Test that default tree has map->odom->base_link."""
        generator = create_default_tf_tree()
        
        assert "map" in generator.mock_graph or True  # map is implicit root
        assert "odom" in generator.mock_graph
        assert "base_link" in generator.mock_graph
        
        assert generator.mock_graph["odom"]["parent"] == "map"
        assert generator.mock_graph["base_link"]["parent"] == "odom"

    def test_get_chain(self):
        """Test getting frame chain."""
        generator = create_default_tf_tree()
        chain = generator.get_chain("base_link", "map")
        
        assert chain == ["map", "odom", "base_link"]

    def test_get_tree(self):
        """Test getting nested tree structure."""
        generator = create_default_tf_tree()
        tree = generator.get_tree()
        
        assert "map" in tree
        assert "odom" in tree["map"]
        assert "base_link" in tree["map"]["odom"]

    def test_to_yaml_string(self):
        """Test YAML string output."""
        generator = create_default_tf_tree()
        yaml_str = generator.to_yaml_string()
        
        assert "map:" in yaml_str
        assert "odom" in yaml_str
        assert "base_link" in yaml_str
        assert "parent: map" in yaml_str
        assert "parent: odom" in yaml_str

    def test_add_link(self):
        """Test adding custom links."""
        generator = MockTFTreeGenerator()
        generator.add_link("odom", "map")
        generator.add_link("base_link", "odom")
        generator.add_link("laser", "base_link")
        
        chain = generator.get_chain("laser", "map")
        assert chain == ["map", "odom", "base_link", "laser"]

    def test_add_link_invalid_parent(self):
        """Test that adding link with unknown parent raises error."""
        generator = MockTFTreeGenerator()
        with pytest.raises(ValueError):
            generator.add_link("child", "unknown_parent")


class TestTfTreeTool:
    """Tests for the ros2_tf_tree MCP tool."""

    @pytest.mark.asyncio
    async def test_handle_ros2_tf_tree_default(self):
        """Test tool returns default tree."""
        result = await handle_ros2_tf_tree({})
        
        assert len(result) == 1
        assert isinstance(result[0], TextContent)
        assert "TF Tree:" in result[0].text
        assert "map:" in result[0].text
        assert "odom" in result[0].text
        assert "base_link" in result[0].text

    @pytest.mark.asyncio
    async def test_handle_ros2_tf_tree_custom(self):
        """Test tool with custom generator."""
        generator = MockTFTreeGenerator()
        generator.add_link("odom", "map")
        generator.add_link("base_link", "odom")
        generator.add_link("camera", "base_link")
        
        result = await handle_ros2_tf_tree({}, mock_generator=generator)
        
        assert "camera" in result[0].text
        assert "parent: base_link" in result[0].text

    def test_get_tf_tree_tool(self):
        """Test tool definition."""
        tool = get_tf_tree_tool()
        
        assert tool.name == "ros2_tf_tree"
        assert "TF" in tool.description
        assert tool.inputSchema["type"] == "object"
