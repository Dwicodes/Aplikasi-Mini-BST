import json

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

    def to_dict(self):
        return {
            "data": self.data,
            "left": self.left.to_dict() if self.left else None,
            "right": self.right.to_dict() if self.right else None
        }

    @staticmethod
    def from_dict(data):
        if data is None:
            return None
        node = Node(data["data"])
        node.left = Node.from_dict(data["left"])
        node.right = Node.from_dict(data["right"])
        return node


class BinarySearchTree:
    def __init__(self):
        self.root = None

    # --- semua fungsi insert, delete, search, traversal tetap sama ---

    def save_to_file(self, filename):
        with open(filename, 'w') as f:
            json.dump(self.root.to_dict() if self.root else None, f)

    def load_from_file(self, filename):
        try:
            with open(filename, 'r') as f:
                data = json.load(f)
                self.root = Node.from_dict(data)
        except FileNotFoundError:
            self.root = None
