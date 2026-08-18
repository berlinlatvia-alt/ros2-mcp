"""Mock TF Tree tool for ros2-mcp."""

from typing import Dict, List, Any
from dataclasses import dataclass, field


@dataclass
class TFNode:
    """Represents a node in the TF tree."""
    frame_id: str
    parent_id: str = ""
    children: List[str] = field(default_factory=list)


class MockTFTree:
    """Mock TF Tree that returns a fixed map->odom->base_link structure."""
    
    def __init__(self):
        self.nodes: Dict[str, TFNode] = {}
        self._build_default_tree()
    
    def _build_default_tree(self) -> None:
        """Build the default TF tree: map -> odom -> base_link."""
        # Root frame
        self.nodes["map"] = TFNode(frame_id="map", parent_id="")
        # Intermediate frame
        self.nodes["odom"] = TFNode(frame_id="odom", parent_id="map")
        self.nodes["map"].children.append("odom")
        # Leaf frame
        self.nodes["base_link"] = TFNode(frame_id="base_link", parent_id="odom")
        self.nodes["odom"].children.append("base_link")
    
    def get_tree(self) -> Dict[str, Any]:
        """Get the full TF tree as a dictionary."""
        return {
            "frames": [
                {
                    "frame_id": node.frame_id,
                    "parent_id": node.parent_id,
                    "children": node.children
                }
                for node in self.nodes.values()
            ],
            "root": "map"
        }
    
    def get_tree_string(self) -> str:
        """Get the TF tree as a formatted string."""
        lines = ["TF Tree:", "map"]
        if "odom" in self.nodes:
            lines.append("└── odom")
            if "base_link" in self.nodes:
                lines.append("    └── base_link")
        return "\n".join(lines)


# Global instance for the tool
tf_tree = MockTFTree()


def get_tf_tree() -> Dict[str, Any]:
    """MCP tool: Get the mock TF tree."""
    return tf_tree.get_tree()


def get_tf_tree_string() -> str:
    """MCP tool: Get the mock TF tree as a formatted string."""
    return tf_tree.get_tree_string()
