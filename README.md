# Árboles Binarios de Búsqueda - Recorridos (Preorder y Postorder)

Examen práctico: implementación de dos recorridos sobre un Árbol Binario de Búsqueda (BST) usando ejercicios de HackerRank.

## Ejercicios resueltos

1. **Tree: Preorder Traversal** — [`preOrder.py`](./preOrder.py)
2. **Tree: Postorder Traversal** — [`postOrder.py`](./postOrder.py)

## Descripción

Ambos ejercicios parten de una misma clase `BinarySearchTree`, que inserta valores respetando la propiedad de orden de un BST (menores a la izquierda, mayores a la derecha). Sobre ese árbol se implementa la función de recorrido correspondiente:

- **Preorder** → Raíz → Izquierda → Derecha
- **Postorder** → Izquierda → Derecha → Raíz

## Cómo poner a funcionar el programa

### Requisitos

- Python 3.8 o superior (no requiere librerías externas)

### Ejecución

Cada script se ejecuta de forma independiente y espera la entrada estándar (stdin) con:

1. Una línea con la cantidad de nodos `t`
2. Una línea con `t` valores enteros separados por espacio (el orden de inserción en el árbol)

**Preorder:**

```bash
python3 preOrder.py
```

Ejemplo de entrada:

```
6
1 2 5 3 6 4
```

Salida esperada:

```
1 2 5 3 4 6
```

**Postorder:**

```bash
python3 postOrder.py
```

Con la misma entrada, la salida esperada es:

```
4 3 6 5 2 1
```

También puedes pasar la entrada desde un archivo o con `echo`:

```bash
echo "6
1 2 5 3 6 4" | python3 preOrder.py
```

## Complejidad computacional (resumen)

| Recorrido | Tiempo | Espacio (mejor caso) | Espacio (peor caso) |
|---|---|---|---|
| Preorder  | O(n) | O(log n) | O(n) |
| Postorder | O(n) | O(log n) | O(n) |

*n* = número de nodos del árbol. *h* = altura del árbol (usada en el espacio, por la pila de recursión).

El análisis detallado se encuentra en el informe adjunto (`informe_complejidad_computacional.docx`).

## Estructura del repositorio

```
.
├── README.md
├── preOrder.py
├── postOrder.py
└── informe_complejidad_computacional.docx
```

## Autor

_(Agrega aquí tu nombre y curso)_
