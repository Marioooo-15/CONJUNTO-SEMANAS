# Reporte: Laboratorio de Consolidación

## Ejercicio 1: Detección de Patrones

### Análisis de Árboles de Recursión (n=4)

1.  **Tribonacci (`misterio_A`)**:
    -   **¿Repeticiones?** SÍ.
    -   `A(4)` llama a `A(3)`, `A(2)`, `A(1)`.
    -   `A(3)` llama a `A(2)`, `A(1)`, `A(0)`.
    -   Se observa que `A(2)` y `A(1)` se recalculan múltiples veces.
    -   **Conclusión**: Candidato ideal para DP.

2.  **Suma Acumulativa (`misterio_B`)**:
    -   **¿Repeticiones?** NO.
    -   `B(4)` -> `B(3)` -> `B(2)` -> `B(1)`.
    -   Es una línea recta de llamadas.
    -   **Conclusión**: No requiere DP (es recursión lineal simple).

3.  **Factorial (`misterio_C`)**:
    -   **¿Repeticiones?** NO.
    -   Similar a la suma acumulativa, cada subproblema `(n-1)` es único y necesario solo una vez para `n`.
    -   **Conclusión**: No requiere DP.

## Ejercicio 2: Transformación Guiada
Se implementaron las tres versiones para el problema de "Formas de formar un número" (similar a Fibonacci/Escaleras).
-   **Ingenuo**: Exponencial $O(2^n)$.
-   **Memoización**: Lineal $O(n)$, útil si el espacio de estados es disperso (no es el caso aquí, pero es buena práctica).
-   **Tabulación**: Lineal $O(n)$, más eficiente en memoria y evita overhead de recursión.

## Ejercicio 3: Cambio de Monedas
Se resolvió el problema para monedas `{1, 3, 4}`.
-   **Recurrencia**: `dp[i] = 1 + min(dp[i-1], dp[i-3], dp[i-4])`.
-   **Ejemplo n=6**:
    -   `dp[0]=0`
    -   `dp[1]=1` (usando 1)
    -   `dp[2]=2` (1+1)
    -   `dp[3]=1` (usando 3)
    -   `dp[4]=1` (usando 4)
    -   `dp[5]=2` (4+1 o 1+4)
    -   `dp[6]=2` (3+3) -> **Óptimo: 2 monedas**.

## Ejercicio 4: Debugging DP
Errores encontrados y corregidos en el código original:
1.  **Tamaño del Array**: `new int[n]` no permite acceder al índice `n`. Se corrigió a `new int[n + 1]`.
2.  **Límites del Bucle**: `range(2, n)` en Python (o `< n` en C#) excluye `n`. Se debe iterar hasta `i <= n`.
3.  **Casos Base**: Faltaba inicializar `dp[0]`.

## Reflexión Final
Los errores más comunes en DP suelen ser "Off-by-one" (errores por uno en índices o tamaños de array) y falta de casos base correctos. La tabulación requiere cuidado extra con los índices, mientras que la memoización es más indulgente pero consume más memoria de pila.
