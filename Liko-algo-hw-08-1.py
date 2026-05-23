"""
Завдання 1
Напишіть алгоритм (функцію), який знаходить найменше значення
у двійковому дереві пошуку або в AVL-дереві.
"""


class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def insert(root, value):
    if root is None:
        return Node(value)
    if value < root.value:
        root.left = insert(root.left, value)
    else:
        root.right = insert(root.right, value)
    return root


def find_min(root):
    if root is None:
        return None
    current = root
    while current.left is not None:
        current = current.left
    return current.value


def main():
    values = [50, 30, 70, 20, 40, 60, 80, 10]
    root = None
    for v in values:
        root = insert(root, v)

    print(f"Значення у дереві: {values}")
    print(f"Найменше значення: {find_min(root)}")


if __name__ == "__main__":
    main()
