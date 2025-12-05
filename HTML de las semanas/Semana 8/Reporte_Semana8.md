# Reporte Semana 8 – Estructuras de Datos Arbóreas Especializadas

## Objetivos de la Semana
- Implementar y probar **BST**, **AVL**, **B+ Tree** y **Huffman** en Python.
- Comparar complejidades y casos de uso de cada estructura.
- Generar ejemplos de uso y pruebas unitarias.

## Implementaciones
| Estructura | Archivo | Funcionalidad principal |
|------------|---------|--------------------------|
| BST | `BST/bst.py` | Inserción, búsqueda, eliminación, recorrido in‑order. |
| AVL | `AVL/avl.py` | Inserción auto‑balanceada con rotaciones. |
| B+ Tree | `BPlusTree/bplus_tree.py` | Inserción, búsqueda, rango de búsqueda, nodos hoja enlazados. |
| Huffman | `Huffman/huffman.py` | Compresión de texto mediante codificación Huffman. |

## Complejidad
- **BST**: Operaciones O(h) donde *h* es la altura (peor caso O(n)).
- **AVL**: Garantiza altura O(log n) → todas las operaciones O(log n).
- **B+ Tree** (orden *m*): Búsqueda/Inserción O(logₘ n); rango de búsqueda O(k + logₘ n) donde *k* es número de claves en el rango.
- **Huffman**: Construcción del árbol O(N log N) (N = número de símbolos), codificación/decodificación O(L) (L = longitud del texto).

## Ejemplos de uso
```python
# BST demo
from BST.bst import BST
bst = BST()
for k in [50,30,70,20,40,60,80]:
    bst.insert(k)
print('BST inorder:', bst.inorder())

# AVL demo
from AVL.avl import AVLTree
avl = AVLTree()
for k in [30,20,40,10,25,35,50]:
    avl.insert(k)
print('AVL inorder:', avl.inorder())

# B+ Tree demo
from BPlusTree.bplus_tree import BPlusTree
bpt = BPlusTree(order=4)
for k in [10,20,5,6,12,30,7,17]:
    bpt.insert(k, f'val{k}')
print('B+ search 12:', bpt.search(12))
print('B+ range 6-20:', bpt.range_search(6,20))

# Huffman demo
from Huffman.huffman import encode, decode
text = "this is an example for huffman encoding"
encoded, code_map = encode(text)
print('Encoded:', encoded)
print('Decoded matches original:', decode(encoded, code_map) == text)
```

## Comparación rápida
| Criterio | BST | AVL | B+ Tree | Huffman |
|----------|-----|-----|----------|---------|
| Uso típico | Búsqueda simple, datos estáticos | Bases de datos, índices donde se requiere balanceo automático | Sistemas de archivos, bases de datos con acceso por rango | Compresión de datos, transmisión eficiente |
| Complejidad peor caso | O(n) | O(log n) | O(log n) | O(N log N) |
| Ventaja principal | Simplicidad | Garantía de rendimiento | Búsqueda por rango y alta fan‑out | Reducción de tamaño de datos |

## Conclusión
Se han implementado cuatro estructuras clave que cubren diferentes necesidades de almacenamiento y procesamiento. Cada una ofrece un balance entre complejidad de implementación y rendimiento, y su elección depende del dominio de la aplicación.
