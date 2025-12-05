from collections import defaultdict
import os

def load_graph(file_path, is_directed=True):
    adj = defaultdict(list)
    if not os.path.exists(file_path):
        print(f"❌ Error: Archivo {file_path} no encontrado.")
        return adj
    
    with open(file_path, 'r', encoding='utf-8') as f:
        for line in f:
            parts = line.strip().split()
            if len(parts) < 2: continue
            u, v = parts[0], parts[1]
            w = float(parts[2]) if len(parts) > 2 else 1.0
            adj[u].append((v, w))
            if not is_directed:
                adj[v].append((u, w))
    return dict(adj)

def analyze(graph, name):
    print(f"\n🔍 Análisis de {name}")
    vertices = sorted(graph.keys())
    print(f"   Vértices: {len(vertices)}")
    total_edges = sum(len(v) for v in graph.values())
    print(f"   Aristas (conexiones): {total_edges}")
    
    for v in vertices:
        neighbors = graph[v]
        deg = len(neighbors)
        n_str = ", ".join([f"{n}({w})" for n, w in neighbors])
        print(f"   {v} (Grado {deg}): [{n_str}]")

if __name__ == "__main__":
    print("🐍 Análisis de Grafos con Python")
    
    # Analizar No Dirigido (asumiendo que el archivo tiene aristas únicas y load_graph las duplica si is_directed=False)
    # Pero nuestro C# exportó aristas únicas para el no dirigido.
    # Si usamos is_directed=False aquí, duplicará las aristas en memoria para representar la bidireccionalidad.
    g_undirected = load_graph("edges_undirected.txt", is_directed=False)
    analyze(g_undirected, "Grafo No Dirigido")
    
    # Analizar Dirigido
    g_directed = load_graph("edges_directed.txt", is_directed=True)
    analyze(g_directed, "Grafo Dirigido")
