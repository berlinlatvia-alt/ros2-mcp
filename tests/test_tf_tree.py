"""Tests for TF tree tool."""
import pytest
from src.ros2_mcp.tools.tf_tree import (
    get_tf_tree_tool,
    get_mock_tf_tree,
    format_tf_tree,
    handle_get_tf_tree,
)


def test_get_tf_tree_tool_definition():
    """Test that the tool definition is correct."""
    tool = get_tf_tree_tool()
    assert tool.name == "get_tf_tree"
    assert "TF tree" in tool.description
    assert tool.inputSchema == {
        "type": "object",
        "properties": {},
        "additionalProperties": False,
    }


def test_get_mock_tf_tree_structure():
    """Test that mock TF tree has correct structure."""
    tree = get_mock_tf_tree()
    
    assert "frames" in tree
    assert "edges" in tree
    assert len(tree["frames"]) == 3
    assert len(tree["edges"]) == 2
    
    # Check frame IDs
    frame_ids = {f["frame_id"] for f in tree["frames"]}
    assert frame_ids == {"map", "odom", "base_link"}
    
    # Check hierarchy
    map_frame = next(f for f in tree["frames"] if f["frame_id"] == "map")
    assert map_frame["parent_id"] is None
    assert map_frame["children"] == ["odom"]
    
    odom_frame = next(f for f in tree["frames"] if f["frame_id"] == "odom")
    assert odom_frame["parent_id"] == "map"
    assert odom_frame["children"] == ["base_link"]
    
    base_link_frame = next(f for f in tree["frames"] if f["frame_id"] == "base_link")
    assert base_link_frame["parent_id"] == "odom"
    assert base_link_frame["children"] == []
    
    # Check edges
    edges = tree["edges"]
    assert {"parent": "map", "child": "odom"} in edges
    assert {"parent": "odom", "child": "base_link"} in edges


def test_format_tf_tree():
    """Test TF tree formatting."""
    tree = get_mock_tf_tree()
    formatted = format_tf_tree(tree)
    
    assert "TF Tree:" in formatted
    assert "map" in formatted
    assert "odom" in formatted
    assert "base_link" in formatted
    assert "parent=(root)" in formatted or "parent=None" in formatted


def test_handle_get_tf_tree():
    """Test tool handler returns correct content."""
    result = handle_get_tf_tree({})
    
    assert "content" in result
    assert len(result["content"]) == 1
    assert result["content"][0]["type"] == "text"
    assert "TF Tree:" in result["content"][0]["text"]
    assert "map" in result["content"][0]["text"]
    assert "odom" in result["content"][0]["text"]
    assert "base_link" in result["content"][0]["text"]


def test_tf_tree_hierarchy_map_odom_base_link():
    """Test that TF tree follows map→odom→base_link hierarchy."""
    tree = get_mock_tf_tree()
    
    # Build parent map
    parent_map = {f["frame_id"]: f["parent_id"] for f in tree["frames"]}
    
    # Verify chain: base_link -> odom -> map -> None
    assert parent_map["base_link"] == "odom"
    assert parent_map["odom"] == "map"
    assert parent_map["map"] is None
