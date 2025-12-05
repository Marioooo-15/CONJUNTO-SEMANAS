# Reporte: Puente Conceptual - De Recursividad a DP

## Descripción del Problema
El problema consiste en encontrar el número de formas distintas de subir una escalera de $n$ escalones, pudiendo subir 1, 2 o 3 escalones en cada paso.

## Análisis de la Solución

### Relación de Recurrencia
Para llegar al escalón $n$, pudimos haber venido de:
1.  El escalón $n-1$ (dando 1 paso).
2.  El escalón $n-2$ (dando 2 pasos).
3.  El escalón $n-3$ (dando 3 pasos).

Por lo tanto, la función recursiva es:
$$ f(n) = f(n-1) + f(n-2) + f(n-3) $$

### Casos Base
- $f(0) = 1$: Hay 1 forma de estar en el suelo (no subir nada).
- $f(n) = 0$ si $n < 0$: No se puede subir escalones negativos.
- Derivados:
    - $f(1) = 1$ (1)
    - $f(2) = 2$ (1+1, 2)
    - $f(3) = 4$ (1+1+1, 1+2, 2+1, 3)

### Complejidad

#### Recursividad Ingenua (Sin Memoización)
- **Complejidad Temporal**: $O(3^n)$. El árbol de llamadas crece exponencialmente porque cada llamada genera 3 ramas.
- **Complejidad Espacial**: $O(n)$ debido a la profundidad de la pila de llamadas.

#### Programación Dinámica (Memoización y Tabulación)
- **Complejidad Temporal**: $O(n)$. Calculamos cada valor de 0 a $n$ una sola vez.
- **Complejidad Espacial**: $O(n)$. Necesitamos un arreglo o diccionario de tamaño $n$ para almacenar los resultados intermedios.

## Conclusión
La aplicación de Programación Dinámica transforma un problema intratable para $n$ grandes (exponencial) en uno lineal muy eficiente. Al permitir pasos de tamaño 3, simplemente expandimos la recurrencia de Fibonacci ($f(n-1)+f(n-2)$) a una "Tribonacci" ($f(n-1)+f(n-2)+f(n-3)$).
