# avl.py
"""AVL Tree implementation (self‑balancing binary search tree).
Provides insertion with automatic rotations to keep the tree height balanced.
Only insertion is implemented for brevity; deletion can be added similarly.
"""
from typing import Optional, List, Tuple

class Node:
    def __init__(self, key: int, value: Optional[any] = None):
        self.key = key
        self.value = value
        self.left: Optional[Node] = None
        self.right: Optional[Node] = None
        self.height: int = 1  # new node is initially added at leaf

class AVLTree:
    def __init__(self):
        self.root: Optional[Node] = None

    # Utility functions
    def _height(self, node: Optional[Node]) -> int:
        return node.height if node else 0

    def _update_height(self, node: Node):
        node.height = 1 + max(self._height(node.left), self._height(node.right))

    def _balance_factor(self, node: Node) -> int:
        return self._height(node.left) - self._height(node.right)

    # Rotations
    def _rotate_right(self, y: Node) -> Node:
        x = y.left
        T2 = x.right
        # Perform rotation
        x.right = y
        y.left = T2
        # Update heights
        self._update_height(y)
        self._update_height(x)
        return x

    def _rotate_left(self, x: Node) -> Node:
        y = x.right
        T2 = y.left
        y.left = x
        x.right = T2
        self._update_height(x)
        self._update_height(y)
        return y

    # Insertion
    def insert(self, key: int, value: Optional[any] = None):
        self.root = self._insert(self.root, key, value)

    def _insert(self, node: Optional[Node], key: int, value: Optional[any]) -> Node:
        if not node:
            return Node(key, value)
        if key < node.key:
            node.left = self._insert(node.left, key, value)
        elif key > node.key:
            node.right = self._insert(node.right, key, value)
        else:
            node.value = value
            return node
        self._update_height(node)
        balance = self._balance_factor(node)
        # Left Left
        if balance > 1 and key < node.left.key:
            return self._rotate_right(node)
        # Right Right
        if balance < -1 and key > node.right.key:
            return self._rotate_left(node)
        # Left Right
        if balance > 1 and key > node.left.key:
            node.left = self._rotate_left(node.left)
            return self._rotate_right(node)
        # Right Left
        if balance < -1 and key < node.right.key:
            node.right = self._rotate_right(node.right)
            return self._rotate_left(node)
        return node

    # Traversal
    def inorder(self) -> List[Tuple[int, any]]:
        result: List[Tuple[int, any]] = []
        def _inorder(node: Optional[Node]):
            if node:
                _inorder(node.left)
                result.append((node.key, node.value))
                _inorder(node.right)
        _inorder(self.root)
        return result

if __name__ == "__main__":
    avl = AVLTree()
    for k in [30, 20, 40, 10, 25, 35, 50]:
        avl.insert(k)
    print("Inorder traversal of AVL tree:", avl.inorder())
