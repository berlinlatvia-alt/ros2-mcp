"""Tests for the mock TF tree tool."""

import pytest
from ros2_mcp.mock.tf_tree import MockTFTree, get_tf_tree, get_tf_tree_string


def test_mock_tf_tree_default_structure():
    """Test that the default TF tree has map->odom->base_link."""
    tree = MockTFTree()
    result = tree.get_tree()
    
    assert "frames" in result
    assert result["root"] == "map"
    
    frames = {f["frame_id"]: f for f in result["frames"]}
    
    # Check map (root)
    assert "map" in frames
    assert frames["map"]["parent_id"] == ""
    assert frames["map"]["children"] == ["odom"]
    
    # Check odom (child of map)
    assert "odom" in frames
    assert frames["odom"]["parent_id"] == "map"
    assert frames["odom"]["children"] == ["base_link"]
    
    # Check base_link (child of odom)
    assert "base_link" in frames
    assert frames["base_link"]["parent_id"] == "odom"
    assert frames["base_link"]["children"] == []


def test_get_tf_tree_tool():
    """Test the get_tf_tree tool function."""
    result = get_tf_tree()
    
    assert isinstance(result, dict)
    assert "frames" in result
    assert result["root"] == "map"
    
    frame_ids = [f["frame_id"] for f in result["frames"]]
    assert set(frame_ids) == {"map", "odom", "base_link"}


def test_get_tf_tree_string_tool():
    """Test the get_tf_tree_string tool function."""
    result = get_tf_tree_string()
    
    assert isinstance(result, str)
    assert "map" in result
    assert "odom" in result
    assert "base_link" in result
    assert "TF Tree:" in result


def test_tf_tree_hierarchy():
    """Test the parent-child hierarchy is correct."""
    tree = MockTFTree()
    result = tree.get_tree()
    
    frames = {f["frame_id"]: f for f in result["frames"]}
    
    # Verify hierarchy: map -> odom -> base_link
    assert frames["odom"]["parent_id"] == "map"
    assert frames["base_link"]["parent_id"] == "odom"
    assert frames["map"]["parent_id"] == ""
    
    # Verify children
    assert "odom" in frames["map"]["children"]
    assert "base_link" in frames["odom"]["children"]
    assert frames["base_link"]["children"] == []
