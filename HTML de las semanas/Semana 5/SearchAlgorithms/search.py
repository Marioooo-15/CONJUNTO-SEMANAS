from collections import deque

class Graph:
    def __init__(self):
        self.adj = {}

    def add_edge(self, u, v):
        if u not in self.adj: self.adj[u] = []
        if v not in self.adj: self.adj[v] = []
        self.adj[u].append(v)
        self.adj[v].append(u)

    def bfs(self, start):
        print(f"\n🌊 BFS desde {start}:")
        visited = set()
        queue = deque([start])
        visited.add(start)

        path = []
        while queue:
            current = queue.popleft()
            path.append(current)

            for neighbor in self.adj.get(current, []):
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
        print(" -> ".join(path))

    def dfs_iterative(self, start):
        print(f"\n🌲 DFS Iterativo desde {start}:")
        visited = set()
        stack = [start]
        path = []

        while stack:
            current = stack.pop()
            if current not in visited:
                visited.add(current)
                path.append(current)
                # Reverse neighbors to visit in order (optional but common for stack)
                for neighbor in reversed(self.adj.get(current, [])):
                    if neighbor not in visited:
                        stack.append(neighbor)
        print(" -> ".join(path))

    def dfs_recursive(self, start):
        print(f"\n🌲 DFS Recursivo desde {start}:")
        visited = set()
        path = []
        self._dfs_helper(start, visited, path)
        print(" -> ".join(path))

    def _dfs_helper(self, node, visited, path):
        visited.add(node)
        path.append(node)
        for neighbor in self.adj.get(node, []):
            if neighbor not in visited:
                self._dfs_helper(neighbor, visited, path)

if __name__ == "__main__":
    g = Graph()
    edges = [("A","B"), ("A","C"), ("B","D"), ("B","E"), ("C","F"), ("E","G")]
    for u, v in edges:
        g.add_edge(u, v)

    g.bfs("A")
    g.dfs_iterative("A")
    g.dfs_recursive("A")
