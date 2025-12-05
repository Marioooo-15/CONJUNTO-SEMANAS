# Reporte Semana 5: Algoritmos de Búsqueda (BFS y DFS)

## Comparación de Algoritmos

### BFS (Breadth-First Search)
-   **Estrategia**: Explora nivel por nivel (ondas expansivas).
-   **Estructura**: Cola (FIFO).
-   **Uso Ideal**: Encontrar el camino más corto en grafos no ponderados.
-   **Memoria**: Proporcional al ancho máximo del grafo (puede ser alto en grafos densos).

### DFS (Depth-First Search)
-   **Estrategia**: Explora tan profundo como sea posible antes de retroceder.
-   **Estructura**: Pila (LIFO) o Recursión.
-   **Uso Ideal**: Detección de ciclos, ordenamiento topológico, puzzles (backtracking).
-   **Memoria**: Proporcional a la profundidad máxima (eficiente en grafos anchos pero poco profundos).

## Análisis de Resultados
En el grafo de ejemplo (A conectado a B,C; B a D,E; C a F; E a G):
-   **BFS** visita: A -> B -> C -> D -> E -> F -> G (Nivel 0, luego 1, luego 2, luego 3).
-   **DFS** visita: A -> B -> E -> G -> D -> C -> F (Una rama profunda primero).

## Conclusión
Ambos algoritmos tienen complejidad temporal $O(V+E)$, pero sus patrones de visita y uso de memoria difieren significativamente. La elección depende de la propiedad que se busque (camino corto vs exhaustividad/ciclos).
