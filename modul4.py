"""Завдання 4. Візуалізація піраміди.

Побудова бінарного дерева з масиву купи та його візуалізація
за допомогою networkx і matplotlib.
"""

import uuid
from pathlib import Path

import matplotlib.pyplot as plt
import networkx as nx


PositionMap = dict[str, tuple[int | float, int | float]]


class Node:
    """Вузол дерева, який представляє один елемент купи."""

    def __init__(self, key: int, color: str = "skyblue") -> None:
        self.left: Node | None = None
        self.right: Node | None = None
        self.val = key
        self.color = color
        # Унікальний id потрібен, щоб networkx розрізняв вузли з однаковими значеннями.
        self.id = str(uuid.uuid4())


def add_edges(
    graph: nx.DiGraph,
    node: Node | None,
    positions: PositionMap,
    x: float = 0,
    y: float = 0,
    layer: int = 1,
) -> nx.DiGraph:
    """Рекурсивно додає вузли дерева до графа та обчислює їхні координати."""
    if node is not None:
        graph.add_node(node.id, color=node.color, label=node.val)

        if node.left is not None:
            graph.add_edge(node.id, node.left.id)
            # Зміщуємо лівого нащадка лівіше і нижче від батьківського вузла.
            left_x = x - 1 / 2**layer
            positions[node.left.id] = (left_x, y - 1)
            add_edges(graph, node.left, positions, x=left_x, y=y - 1, layer=layer + 1)

        if node.right is not None:
            graph.add_edge(node.id, node.right.id)
            # Зміщуємо правого нащадка правіше і нижче від батьківського вузла.
            right_x = x + 1 / 2**layer
            positions[node.right.id] = (right_x, y - 1)
            add_edges(graph, node.right, positions, x=right_x, y=y - 1, layer=layer + 1)

    return graph


def build_heap_tree(heap: list[int], index: int = 0) -> Node | None:
    """Будує бінарне дерево з масиву купи за індексами дітей 2*i+1 і 2*i+2."""
    if index >= len(heap):
        return None

    # Кожен елемент масиву купи стає окремим вузлом дерева.
    node = Node(heap[index])
    node.left = build_heap_tree(heap, 2 * index + 1)
    node.right = build_heap_tree(heap, 2 * index + 2)
    return node


def draw_heap(heap: list[int], output_path: str | None = None, show: bool = True) -> None:
    """Візуалізує бінарну купу, подану як масив."""
    if not heap:
        raise ValueError("Купа не може бути порожньою.")

    root = build_heap_tree(heap)
    if root is None:
        raise ValueError("Не вдалося побудувати дерево з купи.")

    tree = nx.DiGraph()
    # Кореневий вузол розташовується у верхній частині зображення.
    positions: PositionMap = {root.id: (0, 0)}
    add_edges(tree, root, positions)

    colors = [data["color"] for _, data in tree.nodes(data=True)]
    labels = {node_id: data["label"] for node_id, data in tree.nodes(data=True)}

    plt.figure(figsize=(10, 6))
    plt.title("Візуалізація бінарної купи")
    nx.draw(
        tree,
        pos=positions,
        labels=labels,
        node_size=2500,
        node_color=colors,
    )

    if output_path is not None:
        plt.savefig(output_path, bbox_inches="tight")

    if show:
        plt.show()

    plt.close()


if __name__ == "__main__":
    # Приклад мін-купи, поданої у вигляді масиву.
    example_heap = [2, 7, 5, 12, 18, 9, 14]
    image_path = Path(__file__).with_name("modul4_heap.png")
    draw_heap(example_heap, output_path=str(image_path), show=False)

    print("Бінарна купа:", example_heap)
    print(f"Візуалізацію збережено у файл: {image_path.name}")
