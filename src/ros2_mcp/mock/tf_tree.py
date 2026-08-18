from typing import Dict, List, Any, Optional


class MockTFTreeGenerator:
    """
    A utility class designed to generate a programmatic, in-memory representation 
    of the ROS 2 Transform (TF) tree structure. This is crucial for mocking 
    complex multi-branch sensor setups and ensuring deterministic unit testing 
    without requiring a live rviz/tf service.

    The generated graph maps each frame_id to its parent frames, allowing 
    for comprehensive traversal and path validation.
    """

    def __init__(self):
        """Initializes the mock graph structure."""
        # Structure: {frame_id: {'parent': parent_id, 'transforms': dict_of_mock_transforms}}
        self.mock_graph: Dict[str, Any] = {}

    def add_link(self, frame_id: str, parent_id: str) -> None:
        """
        Adds a node (frame) and defines its immediate parent in the TF tree.

        Args:
            frame_id (str): The ID of the new link/frame (e.g., 'camera_link').
            parent_id (str): The ID of the frame that is the direct parent 
                             of this link (must already exist or be root).

        Raises:
            ValueError: If the parent_id does not correspond to a known node 
                        in the graph structure.
        """
        if parent_id not in self.mock_graph and parent_id != "map":
            # Allow 'map' as an assumed global root if not explicitly added
            raise ValueError(f"Parent frame ID '{parent_id}' is unknown. Add it first or use 'map' as root.")
        
        self.mock_graph[frame_id] = {
            'parent': parent_id,
            'transforms': {
                'translation': {'x': 0.0, 'y': 0.0, 'z': 0.0},
                'rotation': {'x': 0.0, 'y': 0.0, 'z': 0.0, 'w': 1.0}
            }
        }
        
        # Ensure parent exists in graph
        if parent_id not in self.mock_graph and parent_id != "map":
            self.mock_graph[parent_id] = {
                'parent': None,
                'transforms': {
                    'translation': {'x': 0.0, 'y': 0.0, 'z': 0.0},
                    'rotation': {'x': 0.0, 'y': 0.0, 'z': 0.0, 'w': 1.0}
                }
            }

    def get_tree(self, root: str = "map") -> Dict[str, Any]:
        """
        Returns the TF tree as a nested dictionary starting from root.
        """
        def build_subtree(frame_id: str) -> Dict[str, Any]:
            children = {}
            for child_id, data in self.mock_graph.items():
                if data['parent'] == frame_id:
                    children[child_id] = build_subtree(child_id)
            return children
        
        return {root: build_subtree(root)}

    def get_chain(self, target_frame: str, source_frame: str = "map") -> List[str]:
        """
        Returns the chain of frames from source_frame to target_frame.
        """
        chain = []
        current = target_frame
        
        while current and current != source_frame:
            chain.append(current)
            if current not in self.mock_graph:
                break
            current = self.mock_graph[current]['parent']
        
        chain.append(source_frame)
        return list(reversed(chain))

    def to_yaml_string(self) -> str:
        """Returns a YAML-like string representation of the TF tree."""
        lines = []
        
        def add_frame(frame_id: str, indent: int = 0):
            prefix = "  " * indent
            if frame_id == "map":
                lines.append(f"{prefix}{frame_id}:")
            else:
                parent = self.mock_graph.get(frame_id, {}).get('parent', 'unknown')
                lines.append(f"{prefix}{frame_id} (parent: {parent}):")
            
            for child_id, data in self.mock_graph.items():
                if data['parent'] == frame_id:
                    add_frame(child_id, indent + 1)
        
        add_frame("map")
        return "\n".join(lines)


def create_default_tf_tree() -> MockTFTreeGenerator:
    """Creates a default TF tree with map -> odom -> base_link."""
    generator = MockTFTreeGenerator()
    generator.add_link("odom", "map")
    generator.add_link("base_link", "odom")
    return generator
