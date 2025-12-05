# mst_algorithms.py
"""Implementation of Minimum Spanning Tree algorithms: Prim and Kruskal.

Both algorithms work on undirected weighted graphs represented as adjacency lists.
The graph is given as a dictionary where each key is a node and the value is a list of
 tuples (neighbor, weight).
"""
import heapq
from typing import Dict, List, Tuple, Set

def prim_mst(graph: Dict[int, List[Tuple[int, float]]], start: int = 0) -> List[Tuple[int, int, float]]:
    """Return the edges of the Minimum Spanning Tree using Prim's algorithm.

    Parameters
    ----------
    graph: adjacency list representation of the undirected weighted graph.
    start: node from which to start the algorithm (default 0).

    Returns
    -------
    List of edges (u, v, weight) that form the MST.
    """
    visited: Set[int] = {start}
    edges: List[Tuple[int, int, float]] = []
    # priority queue stores (weight, u, v)
    pq: List[Tuple[float, int, int]] = []
    for v, w in graph.get(start, []):
        heapq.heappush(pq, (w, start, v))
    while pq and len(visited) < len(graph):
        w, u, v = heapq.heappop(pq)
        if v in visited:
            continue
        visited.add(v)
        edges.append((u, v, w))
        for nxt, wgt in graph.get(v, []):
            if nxt not in visited:
                heapq.heappush(pq, (wgt, v, nxt))
    return edges

class UnionFind:
    """Disjoint Set Union (Union‑Find) with path compression and union by rank."""
    def __init__(self, nodes: Set[int]):
        self.parent = {n: n for n in nodes}
        self.rank = {n: 0 for n in nodes}

    def find(self, x: int) -> int:
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x: int, y: int) -> bool:
        xr, yr = self.find(x), self.find(y)
        if xr == yr:
            return False
        if self.rank[xr] < self.rank[yr]:
            self.parent[xr] = yr
        elif self.rank[xr] > self.rank[yr]:
            self.parent[yr] = xr
        else:
            self.parent[yr] = xr
            self.rank[xr] += 1
        return True

def kruskal_mst(graph: Dict[int, List[Tuple[int, float]]]) -> List[Tuple[int, int, float]]:
    """Return the edges of the Minimum Spanning Tree using Kruskal's algorithm.

    The graph is first transformed into an edge list, sorted by weight, and then the
    Union‑Find structure is used to avoid cycles.
    """
    # Build edge list (undirected, avoid duplicates)
    edges: List[Tuple[float, int, int]] = []
    for u, neigh in graph.items():
        for v, w in neigh:
            if u < v:  # ensure each undirected edge appears once
                edges.append((w, u, v))
    edges.sort()
    uf = UnionFind(set(graph.keys()))
    mst: List[Tuple[int, int, float]] = []
    for w, u, v in edges:
        if uf.union(u, v):
            mst.append((u, v, w))
            if len(mst) == len(graph) - 1:
                break
    return mst

if __name__ == "__main__":
    # Simple demo graph
    demo_graph = {
        0: [(1, 4), (2, 3)],
        1: [(0, 4), (2, 1), (3, 2)],
        2: [(0, 3), (1, 1), (3, 4), (4, 5)],
        3: [(1, 2), (2, 4), (4, 1)],
        4: [(2, 5), (3, 1)]
    }
    print("Prim MST:", prim_mst(demo_graph, start=0))
    print("Kruskal MST:", kruskal_mst(demo_graph))
}
