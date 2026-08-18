"""Mock backend for ros2-mcp."""

from typing import Any, Dict, List


class MockROS2Backend:
    """Mock ROS2 backend for testing."""

    def __init__(self):
        self._tf_tree = {
            "frames": [
                {"frame_id": "map", "parent_id": None, "children": ["odom"]},
                {"frame_id": "odom", "parent_id": "map", "children": ["base_link"]},
                {"frame_id": "base_link", "parent_id": "odom", "children": []}
            ],
            "edges": [
                {"parent": "map", "child": "odom"},
                {"parent": "odom", "child": "base_link"}
            ]
        }

    def get_tf_tree(self) -> Dict[str, Any]:
        """Get the mock TF tree."""
        return self._tf_tree
