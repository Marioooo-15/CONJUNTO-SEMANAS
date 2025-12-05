# Reporte: Torres de Hanoi - Recursividad vs Iteración

## Descripción
Se implementaron dos soluciones para el problema de las Torres de Hanoi:
1.  **Recursiva**: Sigue la definición inductiva natural del problema.
2.  **Iterativa**: Simula el proceso basándose en patrones matemáticos (ciclos de discos pares/impares).

## Comparación de Enfoques

| Característica | Recursivo | Iterativo |
| :--- | :--- | :--- |
| **Complejidad Cognitiva** | Baja. Es intuitivo: "Mueve n-1, mueve base, mueve n-1". | Alta. Requiere gestionar estado explícito y paridad. |
| **Líneas de Código** | ~15 líneas (núcleo lógico). | ~50+ líneas. |
| **Uso de Memoria** | $O(n)$ en Stack (pila de llamadas). | $O(n)$ en Heap (para rastrear posiciones). |
| **Riesgos** | Stack Overflow para $n$ muy grande (e.g., > 10,000). | Mayor probabilidad de bugs lógicos al implementar. |

## Resultados de Rendimiento
*(Basado en pruebas locales típicas)*

Ambos algoritmos tienen una complejidad temporal de $O(2^n)$, ya que **deben** realizar $2^n - 1$ movimientos. No hay forma de "atajar" el trabajo.

- Para $n$ pequeños ($n < 15$), la diferencia es despreciable.
- La versión iterativa evita la sobrecarga (overhead) de las llamadas a función, por lo que puede ser ligeramente más rápida en tiempo de CPU puro, pero la gestión de estructuras de datos auxiliares (Diccionarios, Listas) en la implementación iterativa puede anular esa ventaja si no se optimiza al máximo (e.g., usando arrays simples y bitwise operations).

## Conclusión
La recursividad es la herramienta natural para este problema. La versión iterativa es un excelente ejercicio académico para entender cómo los compiladores o procesadores manejan la recursión internamente (usando pilas explícitas o estados), pero raramente es preferible en producción para este caso específico debido a su complejidad de mantenimiento.
