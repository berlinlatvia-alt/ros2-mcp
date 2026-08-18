"""
Tests for the TF tree tool.
"""
import pytest
from ros2_mcp.tools.tf_tree import (
    get_tf_tree_tool,
    get_mock_tf_tree,
    format_tf_tree,
    handle_get_tf_tree
)


def test_get_tf_tree_tool_definition():
    """Test that the TF tree tool is properly defined."""
    tool = get_tf_tree_tool()
    assert tool.name == "get_tf_tree"
    assert tool.description == "Get the ROS2 TF (transform) tree structure"
    assert tool.inputSchema == {
        "type": "object",
        "properties": {},
        "additionalProperties": False
    }


def test_get_mock_tf_tree_structure():
    """Test that the mock TF tree has the correct structure."""
    tree = get_mock_tf_tree()
    
    # Check root frame
    assert tree["root"] == "map"
    
    # Check frames
    frames = {f["frame_id"]: f for f in tree["frames"]}
    assert "map" in frames
    assert "odom" in frames
    assert "base_link" in frames
    
    # Check map frame (root)
    assert frames["map"]["parent_id"] is None
    assert frames["map"]["children"] == ["odom"]
    
    # Check odom frame
    assert frames["odom"]["parent_id"] == "map"
    assert frames["odom"]["children"] == ["base_link"]
    
    # Check base_link frame (leaf)
    assert frames["base_link"]["parent_id"] == "odom"
    assert frames["base_link"]["children"] == []
    
    # Check edges
    edges = tree["edges"]
    assert len(edges) == 2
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
    assert "└──" in formatted


def test_handle_get_tf_tree():
    """Test the TF tree tool handler."""
    result = handle_get_tf_tree({})
    
    assert "content" in result
    assert len(result["content"]) == 1
    assert result["content"][0]["type"] == "text"
    assert "TF Tree:" in result["content"][0]["text"]
    assert "map" in result["content"][0]["text"]
    assert "odom" in result["content"][0]["text"]
    assert "base_link" in result["content"][0]["text"]
    
    # Check structured content
    assert "structured_content" in result
    structured = result["structured_content"]
    assert structured["root"] == "map"
    assert len(structured["frames"]) == 3
    assert len(structured["edges"]) == 2
