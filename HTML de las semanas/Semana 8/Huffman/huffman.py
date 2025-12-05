# huffman.py
"""Huffman coding implementation for compression.
Provides functions to build a Huffman tree from symbol frequencies,
encode a string, and decode a bitstring.
"""
import heapq
from collections import Counter
from typing import Dict, Tuple, List, Optional

class Node:
    def __init__(self, freq: int, symbol: Optional[str] = None, left: Optional['Node'] = None, right: Optional['Node'] = None):
        self.freq = freq
        self.symbol = symbol
        self.left = left
        self.right = right
    def __lt__(self, other: 'Node'):
        return self.freq < other.freq

def build_tree(text: str) -> Node:
    frequency = Counter(text)
    heap: List[Node] = [Node(freq, sym) for sym, freq in frequency.items()]
    heapq.heapify(heap)
    while len(heap) > 1:
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)
        merged = Node(left.freq + right.freq, None, left, right)
        heapq.heappush(heap, merged)
    return heap[0]

def build_codes(root: Node) -> Dict[str, str]:
    codes: Dict[str, str] = {}
    def _traverse(node: Node, prefix: str):
        if node.symbol is not None:
            codes[node.symbol] = prefix
            return
        _traverse(node.left, prefix + '0')
        _traverse(node.right, prefix + '1')
    _traverse(root, '')
    return codes

def encode(text: str) -> Tuple[str, Dict[str, str]]:
    root = build_tree(text)
    codes = build_codes(root)
    encoded = ''.join(codes[ch] for ch in text)
    return encoded, codes

def decode(encoded: str, codes: Dict[str, str]) -> str:
    rev = {v: k for k, v in codes.items()}
    result = []
    buffer = ''
    for bit in encoded:
        buffer += bit
        if buffer in rev:
            result.append(rev[buffer])
            buffer = ''
    return ''.join(result)

if __name__ == "__main__":
    sample = "this is an example for huffman encoding"
    enc, code_map = encode(sample)
    print("Encoded:", enc)
    print("Codes:", code_map)
    dec = decode(enc, code_map)
    print("Decoded matches original:", dec == sample)
