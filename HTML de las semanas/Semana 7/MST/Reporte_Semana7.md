# Reporte Semana 7 – Árboles Generadores Mínimos (MST)

## Objetivos
- Implementar los algoritmos de **Prim** y **Kruskal** para obtener el árbol generador mínimo de un grafo ponderado.
- Comparar complejidad temporal y espacial de ambos enfoques.
- Proveer ejemplos de uso y casos de prueba.

## Algoritmo de Prim
- **Idea**: Crecer el MST a partir de un nodo inicial, siempre añadiendo la arista de menor peso que conecta el árbol parcial con un vértice externo.
- **Estructura clave**: Cola de prioridad (heap) que mantiene las aristas candidatas.
- **Complejidad**: `O((V + E) log V)` con un heap binario.
- **Ventajas**: Ideal para grafos densos cuando se dispone de una representación de lista de adyacencia.
- **Desventajas**: Necesita una estructura de heap y manejo de vértices visitados.

## Algoritmo de Kruskal
- **Idea**: Ordenar todas las aristas por peso y añadirlas una a una siempre que no formen ciclos.
- **Estructura clave**: **Union‑Find** (Disjoint Set Union) con compresión de caminos y unión por rango.
- **Complejidad**: `O(E log E)` (dominada por la ordenación) ≈ `O(E log V)`.
- **Ventajas**: Muy sencillo de implementar; funciona bien con grafos dispersos.
- **Desventajas**: Requiere almacenar todas las aristas, lo que puede ser costoso en grafos densos.

## Comparación rápida
| Criterio | Prim | Kruskal |
|---|---|---|
| Enfoque | Crecimiento incremental desde un nodo | Selección global de aristas |
| Estructura principal | Heap + conjunto de visitados | Union‑Find |
| Complejidad temporal | `O((V+E) log V)` | `O(E log V)` |
| Uso típico | Grafos densos, representación por listas de adyacencia | Grafos dispersos, lista de aristas disponible |

## Código Python
Se incluye el módulo **`mst_algorithms.py`** con ambas implementaciones y una pequeña demo.

## Casos de prueba
```python
from mst_algorithms import prim_mst, kruskal_mst

graph = {
    0: [(1, 4), (2, 3)],
    1: [(0, 4), (2, 1), (3, 2)],
    2: [(0, 3), (1, 1), (3, 4), (4, 5)],
    3: [(1, 2), (2, 4), (4, 1)],
    4: [(2, 5), (3, 1)]
}
print("Prim MST:", prim_mst(graph, start=0))
print("Kruskal MST:", kruskal_mst(graph))
```

## Conclusión
Ambos algoritmos producen el mismo árbol generador mínimo, pero su rendimiento varía según la densidad del grafo y la representación elegida. La elección adecuada depende del contexto del problema.
