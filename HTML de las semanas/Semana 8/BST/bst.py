# bst.py
"""Binary Search Tree (BST) implementation.
Supports insertion, search, deletion, and inorder traversal.
Duplicates are not allowed (each key is unique).
"""
from typing import Optional, List, Tuple

class Node:
    def __init__(self, key: int, value: Optional[any] = None):
        self.key = key
        self.value = value
        self.left: Optional[Node] = None
        self.right: Optional[Node] = None

class BST:
    def __init__(self):
        self.root: Optional[Node] = None

    def insert(self, key: int, value: Optional[any] = None) -> bool:
        """Insert a key/value pair. Returns True if inserted, False if key already exists."""
        if self.root is None:
            self.root = Node(key, value)
            return True
        parent = None
        cur = self.root
        while cur:
            if key == cur.key:
                return False
            parent = cur
            cur = cur.left if key < cur.key else cur.right
        if key < parent.key:
            parent.left = Node(key, value)
        else:
            parent.right = Node(key, value)
        return True

    def search(self, key: int) -> Optional[any]:
        cur = self.root
        while cur:
            if key == cur.key:
                return cur.value
            cur = cur.left if key < cur.key else cur.right
        return None

    def _min_node(self, node: Node) -> Node:
        while node.left:
            node = node.left
        return node

    def delete(self, key: int) -> bool:
        """Delete a node by key. Returns True if deleted, False if not found."""
        def _delete_rec(node: Optional[Node], key: int) -> Optional[Node]:
            if node is None:
                return None
            if key < node.key:
                node.left = _delete_rec(node.left, key)
            elif key > node.key:
                node.right = _delete_rec(node.right, key)
            else:
                if node.left is None:
                    return node.right
                if node.right is None:
                    return node.left
                succ = self._min_node(node.right)
                node.key, node.value = succ.key, succ.value
                node.right = _delete_rec(node.right, succ.key)
            return node
        if self.search(key) is None:
            return False
        self.root = _delete_rec(self.root, key)
        return True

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
    bst = BST()
    for k in [50, 30, 70, 20, 40, 60, 80]:
        bst.insert(k)
    print("Inorder:", bst.inorder())
    bst.delete(70)
    print("After deleting 70:", bst.inorder())
