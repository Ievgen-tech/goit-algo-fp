"""Завдання 5. Візуалізація обходу бінарного дерева.

Побудова дерева з масиву купи та візуалізація обходів DFS і BFS
з використанням унікальних кольорів від темних до світлих відтінків.
"""

import uuid
from collections import deque
from pathlib import Path

import matplotlib.pyplot as plt
import networkx as nx


PositionMap = dict[str, tuple[int | float, int | float]]


class Node:
    """Вузол бінарного дерева."""

    def __init__(self, key: int, color: str = "#1F4E79") -> None:
        self.left: Node | None = None
        self.right: Node | None = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())


def build_heap_tree(heap: list[int], index: int = 0) -> Node | None:
    """Будує бінарне дерево з масиву купи."""
    if index >= len(heap):
        return None

    node = Node(heap[index])
    node.left = build_heap_tree(heap, 2 * index + 1)
    node.right = build_heap_tree(heap, 2 * index + 2)
    return node


def add_edges(
    graph: nx.DiGraph,
    node: Node | None,
    positions: PositionMap,
    x: float = 0,
    y: float = 0,
    layer: int = 1,
) -> nx.DiGraph:
    """Додає вузли і ребра дерева до графа для подальшої візуалізації."""
    if node is not None:
        graph.add_node(node.id, color=node.color, label=node.val)

        if node.left is not None:
            graph.add_edge(node.id, node.left.id)
            left_x = x - 1 / 2**layer
            positions[node.left.id] = (left_x, y - 1)
            add_edges(graph, node.left, positions, x=left_x, y=y - 1, layer=layer + 1)

        if node.right is not None:
            graph.add_edge(node.id, node.right.id)
            right_x = x + 1 / 2**layer
            positions[node.right.id] = (right_x, y - 1)
            add_edges(graph, node.right, positions, x=right_x, y=y - 1, layer=layer + 1)

    return graph


def get_all_nodes(root: Node | None) -> list[Node]:
    """Повертає всі вузли дерева без рекурсії."""
    if root is None:
        return []

    nodes: list[Node] = []
    queue: deque[Node] = deque([root])

    while queue:
        node = queue.popleft()
        nodes.append(node)

        if node.left is not None:
            queue.append(node.left)
        if node.right is not None:
            queue.append(node.right)

    return nodes


def generate_gradient_colors(steps: int) -> list[str]:
    """Створює RGB hex-градієнт від темного до світлого відтінку."""
    if steps <= 0:
        return []

    start_rgb = (20, 60, 120)
    end_rgb = (198, 226, 255)

    if steps == 1:
        red, green, blue = start_rgb
        return [f"#{red:02X}{green:02X}{blue:02X}"]

    colors: list[str] = []
    for index in range(steps):
        ratio = index / (steps - 1)
        red = round(start_rgb[0] + (end_rgb[0] - start_rgb[0]) * ratio)
        green = round(start_rgb[1] + (end_rgb[1] - start_rgb[1]) * ratio)
        blue = round(start_rgb[2] + (end_rgb[2] - start_rgb[2]) * ratio)
        colors.append(f"#{red:02X}{green:02X}{blue:02X}")

    return colors


def dfs_iterative(root: Node | None) -> list[Node]:
    """Обхід дерева в глибину за допомогою стеку."""
    if root is None:
        return []

    order: list[Node] = []
    stack: list[Node] = [root]

    while stack:
        node = stack.pop()
        order.append(node)

        if node.right is not None:
            stack.append(node.right)
        if node.left is not None:
            stack.append(node.left)

    return order


def bfs_iterative(root: Node | None) -> list[Node]:
    """Обхід дерева в ширину за допомогою черги."""
    if root is None:
        return []

    order: list[Node] = []
    queue: deque[Node] = deque([root])

    while queue:
        node = queue.popleft()
        order.append(node)

        if node.left is not None:
            queue.append(node.left)
        if node.right is not None:
            queue.append(node.right)

    return order


def color_nodes_by_order(root: Node, order: list[Node]) -> dict[str, int]:
    """Призначає вузлам унікальні кольори за порядком обходу."""
    for node in get_all_nodes(root):
        node.color = "#D9EAF7"

    colors = generate_gradient_colors(len(order))
    step_by_id: dict[str, int] = {}

    for index, node in enumerate(order, start=1):
        node.color = colors[index - 1]
        step_by_id[node.id] = index

    return step_by_id


def draw_colored_tree(
    root: Node,
    title: str,
    output_path: str,
    step_by_id: dict[str, int],
) -> None:
    """Малює дерево з кольорами, що показують порядок обходу."""
    tree = nx.DiGraph()
    positions: PositionMap = {root.id: (0, 0)}
    add_edges(tree, root, positions)

    colors = [data["color"] for _, data in tree.nodes(data=True)]
    labels = {
        node_id: f"{data['label']}\n{step_by_id[node_id]}"
        for node_id, data in tree.nodes(data=True)
    }

    plt.figure(figsize=(10, 6))
    plt.title(title)
    nx.draw(
        tree,
        pos=positions,
        labels=labels,
        node_size=2500,
        node_color=colors,
    )
    plt.savefig(output_path, bbox_inches="tight")
    plt.close()


def format_order(order: list[Node]) -> list[int]:
    """Повертає значення вузлів у порядку обходу."""
    return [node.val for node in order]


if __name__ == "__main__":
    example_heap = [4, 8, 6, 15, 21, 10, 12]
    tree_root = build_heap_tree(example_heap)

    if tree_root is None:
        raise ValueError("Не вдалося побудувати дерево з купи.")

    dfs_order = dfs_iterative(tree_root)
    dfs_steps = color_nodes_by_order(tree_root, dfs_order)
    dfs_image_path = Path(__file__).with_name("modul5_dfs.png")
    draw_colored_tree(tree_root, "DFS обхід бінарного дерева", str(dfs_image_path), dfs_steps)

    bfs_order = bfs_iterative(tree_root)
    bfs_steps = color_nodes_by_order(tree_root, bfs_order)
    bfs_image_path = Path(__file__).with_name("modul5_bfs.png")
    draw_colored_tree(tree_root, "BFS обхід бінарного дерева", str(bfs_image_path), bfs_steps)

    print("Купа:", example_heap)
    print("DFS:", format_order(dfs_order))
    print("BFS:", format_order(bfs_order))
    print(f"DFS-візуалізацію збережено у файл: {dfs_image_path.name}")
    print(f"BFS-візуалізацію збережено у файл: {bfs_image_path.name}")