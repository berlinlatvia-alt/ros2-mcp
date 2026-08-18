"""
Mock TF Tree implementation for ros2-mcp.
Provides a deterministic TF tree structure for testing without live ROS2.
"""
from typing import Dict, List, Optional, Any
from dataclasses import dataclass, field


@dataclass
class Transform:
    """Represents a coordinate transform between frames."""
    parent: str
    child: str
    translation: Dict[str, float] = field(default_factory=lambda: {"x": 0.0, "y": 0.0, "z": 0.0})
    rotation: Dict[str, float] = field(default_factory=lambda: {"x": 0.0, "y": 0.0, "z": 0.0, "w": 1.0})


class MockTFTree:
    """Mock TF tree that returns a fixed map->odom->base_link hierarchy."""
    
    def __init__(self):
        self.transforms: List[Transform] = [
            Transform(parent="map", child="odom"),
            Transform(parent="odom", child="base_link"),
        ]
        self._build_lookup()
    
    def _build_lookup(self) -> None:
        """Build parent/child lookup dictionaries."""
        self._parent_of: Dict[str, str] = {}
        self._children_of: Dict[str, List[str]] = {}
        for t in self.transforms:
            self._parent_of[t.child] = t.parent
            if t.parent not in self._children_of:
                self._children_of[t.parent] = []
            self._children_of[t.parent].append(t.child)
    
    def get_tree(self) -> Dict[str, Any]:
        """Get the full TF tree as a nested dictionary."""
        def build_node(frame: str) -> Dict[str, Any]:
            node = {"frame": frame, "children": []}
            for child in self._children_of.get(frame, []):
                node["children"].append(build_node(child))
            return node
        
        # Find root(s) - frames with no parent
        all_frames = set(self._parent_of.keys()) | set(self._parent_of.values())
        roots = [f for f in all_frames if f not in self._parent_of]
        
        if len(roots) == 1:
            return build_node(roots[0])
        return {"forest": [build_node(r) for r in roots]}
    
    def get_transforms(self) -> List[Dict[str, Any]]:
        """Get all transforms as a flat list."""
        return [
            {
                "parent": t.parent,
                "child": t.child,
                "translation": t.translation,
                "rotation": t.rotation,
            }
            for t in self.transforms
        ]
    
    def get_chain(self, target_frame: str, source_frame: str) -> Optional[List[str]]:
        """Get the chain of frames from source to target."""
        # Build path from target up to root
        target_path = []
        current = target_frame
        while current in self._parent_of:
            target_path.append(current)
            current = self._parent_of[current]
        target_path.append(current)  # Add root
        
        # Build path from source up to root
        source_path = []
        current = source_frame
        while current in self._parent_of:
            source_path.append(current)
            current = self._parent_of[current]
        source_path.append(current)  # Add root
        
        # Find common ancestor
        target_set = set(target_path)
        common = None
        for frame in source_path:
            if frame in target_set:
                common = frame
                break
        
        if common is None:
            return None
        
        # Build chain from source to target via common ancestor
        chain = []
        for frame in source_path:
            chain.append(frame)
            if frame == common:
                break
        
        # Add path from common to target (reversed)
        target_to_common = []
        for frame in target_path:
            if frame == common:
                break
            target_to_common.append(frame)
        chain.extend(reversed(target_to_common))
        
        return chain


# Global instance for mock mode
_mock_tf_tree: Optional[MockTFTree] = None


def get_mock_tf_tree() -> MockTFTree:
    """Get or create the global mock TF tree instance."""
    global _mock_tf_tree
    if _mock_tf_tree is None:
        _mock_tf_tree = MockTFTree()
    return _mock_tf_tree
