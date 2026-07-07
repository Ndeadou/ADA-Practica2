"""
HackerRank - Tree: Postorder Traversal
https://www.hackerrank.com/challenges/tree-postorder-traversal

Complejidad temporal:  O(n) - cada nodo se visita exactamente una vez
Complejidad espacial:  O(h) - h = altura del arbol (pila de recursion)
                        Mejor caso (arbol balanceado): O(log n)
                        Peor caso (arbol degenerado):  O(n)
"""


class Node:
    def __init__(self, info):
        self.info = info
        self.left = None
        self.right = None
        self.level = None

    def __str__(self):
        return str(self.info)


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def create(self, val):
        if self.root is None:
            self.root = Node(val)
        else:
            current = self.root

            while True:
                if val < current.info:
                    if current.left:
                        current = current.left
                    else:
                        current.left = Node(val)
                        break
                elif val > current.info:
                    if current.right:
                        current = current.right
                    else:
                        current.right = Node(val)
                        break
                else:
                    break


"""
Node is defined as
self.left (the left child of the node)
self.right (the right child of the node)
self.info (the value of the node)
"""


def postOrder(root):
    if root is None:
        return
    postOrder(root.left)
    postOrder(root.right)
    print(root.info, end=' ')


if __name__ == "__main__":
    tree = BinarySearchTree()
    t = int(input())

    arr = list(map(int, input().split()))

    for i in range(t):
        tree.create(arr[i])

    postOrder(tree.root)
