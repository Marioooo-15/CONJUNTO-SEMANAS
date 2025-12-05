# Reporte Semana 6: Algoritmos de Optimización

## Dijkstra vs Floyd-Warshall

### Dijkstra
-   **Propósito**: Caminos más cortos desde un **único origen**.
-   **Complejidad**: $O((V+E) \log V)$ con Heap Binario.
-   **Ventaja**: Muy eficiente para grafos dispersos y cuando solo interesa un punto de partida (ej. GPS desde tu ubicación).
-   **Limitación**: No soporta pesos negativos.

### Floyd-Warshall
-   **Propósito**: Caminos más cortos entre **todos los pares** de nodos.
-   **Complejidad**: $O(V^3)$.
-   **Ventaja**: Implementación muy simple, resuelve el problema completo de conectividad métrica.
-   **Limitación**: Inviable para grafos grandes ($V > 1000$).

## Análisis de Resultados
Con el grafo de prueba:
-   **Dijkstra** calculó correctamente las distancias desde A:
    -   A->D: 7 (ruta A->C->D, costo 5+2).
    -   A->F: 18 (ruta A->C->D->E->F, costo 5+2+4+7).
-   **Floyd-Warshall** generó la matriz completa, confirmando los mismos valores en la fila de A, y proporcionando distancias entre otros pares (ej. B->F directo es 15, pero B->D->E->F es 3+4+7=14, Floyd-Warshall encuentra el 14).

## Conclusión
Para sistemas de navegación en tiempo real (Waze, Google Maps), Dijkstra (o su variante A*) es el estándar debido a la escala del grafo. Floyd-Warshall es útil para análisis estáticos de redes densas y pequeñas o para precomputar tablas de costos en logística fija.
