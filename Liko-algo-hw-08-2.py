"""
Завдання 2
Напишіть алгоритм (функцію), який знаходить суму всіх значень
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


def tree_sum(root):
    if root is None:
        return 0
    return root.value + tree_sum(root.left) + tree_sum(root.right)


def main():
    values = [50, 30, 70, 20, 40, 60, 80, 10]
    root = None
    for v in values:
        root = insert(root, v)

    print(f"Значення у дереві: {values}")
    print(f"Сума всіх значень: {tree_sum(root)}")
    print(f"Перевірка через sum(): {sum(values)}")


if __name__ == "__main__":
    main()
