# Reporte Semana 4: Validación de Propiedades de Grafos

## Algoritmo de Havel-Hakimi
El algoritmo permite determinar si una secuencia de enteros puede representar los grados de un grafo simple no dirigido.
Se basa en la idea de construir el grafo iterativamente: si un nodo tiene grado $d$, debe conectarse a otros $d$ nodos. Si ordenamos los nodos por grado descendente, la estrategia "codiciosa" de conectar el nodo de mayor grado con los siguientes $d$ nodos de mayor grado siempre funciona si la secuencia es gráfica.

## Implementación
Se implementó el algoritmo en C# y Python siguiendo los pasos:
1.  Ordenar la secuencia de forma descendente.
2.  Verificar condiciones básicas (suma par, $d_1 \le n-1$).
3.  Iterativamente:
    -   Remover el primer elemento $d_1$.
    -   Restar 1 a los siguientes $d_1$ elementos.
    -   Si algún elemento se vuelve negativo o no hay suficientes elementos, retornar Falso.
    -   Reordenar la lista.

## Casos de Prueba
Se verificaron los siguientes casos con éxito en ambas implementaciones:
-   `[4, 3, 3, 2, 2, 2, 1, 1]`: **Gráfica**. (Ejemplo del problema).
-   `[3, 3, 3, 1]`: **No Gráfica**. (Falla porque al conectar un nodo de grado 3 a los otros tres, el último nodo de grado 1 se queda sin capacidad de conexión válida o genera inconsistencia).
-   `[3, 3, 3, 3]`: **Gráfica** ($K_4$).

## Conclusión
La validación de secuencias gráficas es fundamental para asegurar que los modelos teóricos de redes (como el mapa urbano) sean realizables físicamente. El algoritmo de Havel-Hakimi es una herramienta constructiva eficiente para esta verificación.
