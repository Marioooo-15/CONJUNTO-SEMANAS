# Reporte Mini-Proyecto: Suma Máxima Sin Adyacentes

## Descripción del Problema
Dado un arreglo de números enteros que representan dinero en casas, encontrar la suma máxima que se puede robar sin robar dos casas adyacentes.

## Estrategia de Solución

### Recurrencia
Para cada casa $i$, tenemos dos opciones:
1.  **Robar la casa $i$**: Ganamos `nums[i]`, pero no podemos robar la casa $i-1$. El problema se reduce a encontrar el máximo hasta $i-2$.
    $$ \text{Opción A} = \text{nums}[i] + f(i-2) $$
2.  **No robar la casa $i$**: No ganamos nada en esta casa, pero mantenemos el máximo acumulado hasta la casa $i-1$.
    $$ \text{Opción B} = f(i-1) $$

$$ f(i) = \max(\text{nums}[i] + f(i-2), f(i-1)) $$

### Implementación

#### Memoización (Top-Down)
-   Empezamos desde la última casa.
-   Guardamos los resultados en un diccionario para evitar recalcular ramas.
-   Complejidad: $O(n)$ tiempo, $O(n)$ espacio (pila + mapa).

#### Tabulación (Bottom-Up)
-   Llenamos un arreglo `dp` desde el inicio.
-   `dp[0] = nums[0]`
-   `dp[1] = max(nums[0], nums[1])`
-   Iteramos de 2 a $n$.
-   Complejidad: $O(n)$ tiempo, $O(n)$ espacio (arreglo `dp`).

## Preferencia Personal
Prefiero el enfoque **Bottom-Up (Tabulación)** para este problema específico porque:
1.  La dependencia de datos es muy clara y lineal (solo necesito $i-1$ y $i-2$).
2.  Esto permitiría una optimización de espacio adicional: en lugar de un arreglo `dp` completo, solo necesitaría dos variables (`prev1`, `prev2`) para reducir el espacio a $O(1)$.
3.  Evita el riesgo de Stack Overflow si el número de casas fuera muy grande.
