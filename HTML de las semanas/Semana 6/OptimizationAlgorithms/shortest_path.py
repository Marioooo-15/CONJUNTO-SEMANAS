import heapq

class Graph:
    def __init__(self):
        self.adj = {}
        self.vertices = set()

    def add_edge(self, u, v, w):
        if u not in self.adj: self.adj[u] = []
        self.adj[u].append((v, w))
        self.vertices.add(u)
        self.vertices.add(v)

    def dijkstra(self, start):
        print(f"\n⚡ Dijkstra desde {start}:")
        distances = {v: float('inf') for v in self.vertices}
        distances[start] = 0
        pq = [(0, start)]
        path = {v: None for v in self.vertices}

        while pq:
            d, u = heapq.heappop(pq)

            if d > distances[u]:
                continue

            if u in self.adj:
                for v, weight in self.adj[u]:
                    if distances[u] + weight < distances[v]:
                        distances[v] = distances[u] + weight
                        path[v] = u
                        heapq.heappush(pq, (distances[v], v))

        for v in sorted(self.vertices):
            print(f"   Distancia a {v}: {distances[v]}")
        return distances

    def floyd_warshall(self):
        print("\n🔗 Floyd-Warshall (Todos los pares):")
        nodes = sorted(list(self.vertices))
        n = len(nodes)
        node_map = {node: i for i, node in enumerate(nodes)}
        
        # Inicializar matriz
        dist = [[float('inf')] * n for _ in range(n)]
        for i in range(n):
            dist[i][i] = 0
            
        for u in self.adj:
            for v, w in self.adj[u]:
                dist[node_map[u]][node_map[v]] = w

        # Algoritmo
        for k in range(n):
            for i in range(n):
                for j in range(n):
                    if dist[i][j] > dist[i][k] + dist[k][j]:
                        dist[i][j] = dist[i][k] + dist[k][j]

        # Imprimir
        print("   Matriz de Distancias:")
        print("      " + "  ".join(nodes))
        for i in range(n):
            row = [f"{dist[i][j]:2}" if dist[i][j] != float('inf') else " ∞" for j in range(n)]
            print(f"   {nodes[i]}: {row}")

if __name__ == "__main__":
    g = Graph()
    # Grafo del ejemplo: A->B(10), A->C(5), B->D(3), C->D(2), C->E(8), D->E(4), B->F(15), E->F(7)
    # Nota: El ejemplo visual era no dirigido o dirigido? Las flechas en mermaid eran --- (no dirigido) pero con pesos.
    # Asumiremos NO dirigido para coincidir con la visualización típica de "caminos", o dirigido si el texto lo implica.
    # El texto dice "A->B", "A->C" en la tabla de Dijkstra, lo que sugiere dirigido o al menos flujo desde A.
    # Implementaremos como DIRIGIDO según la tabla de Dijkstra que muestra A->B pero no B->A.
    
    edges = [
        ('A', 'B', 10), ('A', 'C', 5),
        ('B', 'D', 3), ('C', 'D', 2),
        ('C', 'E', 8), ('D', 'E', 4),
        ('B', 'F', 15), ('E', 'F', 7)
    ]
    
    for u, v, w in edges:
        g.add_edge(u, v, w)
        # Si fuera no dirigido, descomentar:
        # g.add_edge(v, u, w)

    g.dijkstra('A')
    g.floyd_warshall()
