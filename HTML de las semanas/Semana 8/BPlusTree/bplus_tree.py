# bplus_tree.py
"""Simple B+ Tree implementation for educational purposes.
Only supports integer keys and values, insertion, and range search.
This is a minimal implementation suitable for the week 8 activities.
"""
from typing import List, Any, Optional

class BPlusNode:
    def __init__(self, leaf: bool = False):
        self.leaf = leaf
        self.keys: List[int] = []
        self.children: List[Any] = []  # children are BPlusNode or values for leaves
        self.next: Optional['BPlusNode'] = None  # linked list for leaves

class BPlusTree:
    def __init__(self, order: int = 4):
        self.root = BPlusNode(leaf=True)
        self.order = order

    def _find(self, node: BPlusNode, key: int) -> BPlusNode:
        while not node.leaf:
            i = 0
            while i < len(node.keys) and key >= node.keys[i]:
                i += 1
            node = node.children[i]
        return node

    def search(self, key: int) -> Optional[Any]:
        leaf = self._find(self.root, key)
        for i, k in enumerate(leaf.keys):
            if k == key:
                return leaf.children[i]
        return None

    def insert(self, key: int, value: Any):
        leaf = self._find(self.root, key)
        i = 0
        while i < len(leaf.keys) and key > leaf.keys[i]:
            i += 1
        leaf.keys.insert(i, key)
        leaf.children.insert(i, value)
        if len(leaf.keys) > self.order - 1:
            self._split_leaf(leaf)

    def _split_leaf(self, leaf: BPlusNode):
        mid = len(leaf.keys) // 2
        new_leaf = BPlusNode(leaf=True)
        new_leaf.keys = leaf.keys[mid:]
        new_leaf.children = leaf.children[mid:]
        leaf.keys = leaf.keys[:mid]
        leaf.children = leaf.children[:mid]
        new_leaf.next = leaf.next
        leaf.next = new_leaf
        if leaf == self.root:
            new_root = BPlusNode(leaf=False)
            new_root.keys = [new_leaf.keys[0]]
            new_root.children = [leaf, new_leaf]
            self.root = new_root
        else:
            self._insert_in_parent(leaf, new_leaf.keys[0], new_leaf)

    def _insert_in_parent(self, node: BPlusNode, key: int, new_node: BPlusNode):
        parent = self._find_parent(self.root, node)
        if parent is None:
            # create new root
            new_root = BPlusNode(leaf=False)
            new_root.keys = [key]
            new_root.children = [node, new_node]
            self.root = new_root
            return
        i = 0
        while i < len(parent.keys) and key > parent.keys[i]:
            i += 1
        parent.keys.insert(i, key)
        parent.children.insert(i + 1, new_node)
        if len(parent.keys) > self.order - 1:
            self._split_internal(parent)

    def _split_internal(self, node: BPlusNode):
        mid = len(node.keys) // 2
        up_key = node.keys[mid]
        new_node = BPlusNode(leaf=False)
        new_node.keys = node.keys[mid + 1:]
        new_node.children = node.children[mid + 1:]
        node.keys = node.keys[:mid]
        node.children = node.children[:mid + 1]
        if node == self.root:
            new_root = BPlusNode(leaf=False)
            new_root.keys = [up_key]
            new_root.children = [node, new_node]
            self.root = new_root
        else:
            self._insert_in_parent(node, up_key, new_node)

    def _find_parent(self, current: BPlusNode, child: BPlusNode) -> Optional[BPlusNode]:
        if current.leaf:
            return None
        for i, c in enumerate(current.children):
            if c is child:
                return current
            if not c.leaf:
                res = self._find_parent(c, child)
                if res:
                    return res
        return None

    def range_search(self, start: int, end: int) -> List[Any]:
        result = []
        node = self._find(self.root, start)
        while node:
            for i, k in enumerate(node.keys):
                if start <= k <= end:
                    result.append(node.children[i])
                elif k > end:
                    return result
            node = node.next
        return result

if __name__ == "__main__":
    tree = BPlusTree(order=4)
    for k in [10, 20, 5, 6, 12, 30, 7, 17]:
        tree.insert(k, f"val{k}")
    print("Search 12:", tree.search(12))
    print("Range 6-20:", tree.range_search(6, 20))
