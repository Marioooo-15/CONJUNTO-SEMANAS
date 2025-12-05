# Reporte Semana 3: Teoría de Grafos

## Diseño del Mapa
Se modeló un mapa de ciudad con 8 intersecciones (A-H) y 12 conexiones.
- **Vértices**: A (Centro), B (Norte), C (Sur), D (Este), E (Oeste), F (Industrial), G (Hospital), H (Estadio).
- **Representación**: Lista de Adyacencia.
    - **Justificación**: El grafo es disperso (pocas aristas comparado con $n^2$). Una matriz de $8 \times 8$ tendría 64 celdas, muchas vacías. La lista es más eficiente en memoria.

## Implementación
1.  **C# (`Graph<T>`)**:
    -   Clase genérica usando `Dictionary<T, List<(T, double)>>`.
    -   Soporta grafos dirigidos y no dirigidos.
    -   Exporta a `.txt` para interoperabilidad.
2.  **Python**:
    -   Script de análisis que carga los archivos `.txt`.
    -   Calcula grados y muestra vecinos.

## Análisis de Resultados
-   **Grafo No Dirigido**: Las conexiones son simétricas (ir y volver cuesta lo mismo).
-   **Grafo Dirigido**: Se introdujeron calles de un solo sentido (e.g., A->G, B->H) y retornos largos (H->A), lo que cambia la conectividad y los grados de entrada/salida.

## Reflexión
El uso de listas de adyacencia facilita recorrer los vecinos de un nodo, operación clave para algoritmos de búsqueda como BFS o DFS que veremos más adelante. La separación entre generación de datos (C#) y análisis (Python) demuestra cómo integrar diferentes herramientas en un flujo de trabajo de ingeniería de datos.
