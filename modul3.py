# Завдання 3. Дерева, алгоритм Дейкстри
# Знаходження найкоротших шляхів у зваженому графі за допомогою бінарної купи.

import heapq

# Тип для графа: словник {вершина: список (сусід, вага)}
Graph = dict[str, list[tuple[str, int]]]


def dijkstra(graph: Graph, start: str) -> dict[str, float]:
    """
    Знаходить найкоротші відстані від початкової вершини до всіх інших.

    Використовує бінарну мін-купу (heapq) для жадібного вибору вершини
    з найменшою поточною відстанню на кожному кроці.

    :param graph: зважений граф у вигляді словника суміжності
    :param start: початкова вершина
    :return: словник {вершина: найкоротша відстань від start}
    """
    distances: dict[str, float] = {v: float("inf") for v in graph}
    distances[start] = 0

    # Купа зберігає пари (відстань, вершина)
    heap: list[tuple[float, str]] = [(0, start)]

    while heap:
        current_dist, current_vertex = heapq.heappop(heap)

        # Застарілий запис — вершину вже оброблено з меншою відстанню
        if current_dist > distances[current_vertex]:
            continue

        for neighbor, weight in graph[current_vertex]:
            new_dist = current_dist + weight
            if new_dist < distances[neighbor]:
                distances[neighbor] = new_dist
                heapq.heappush(heap, (new_dist, neighbor))

    return distances


def build_graph() -> Graph:
    """Створює зважений неорієнтований граф у вигляді словника суміжності."""
    return {
        "A": [("B", 4), ("C", 2)],
        "B": [("A", 4), ("C", 5), ("D", 10)],
        "C": [("A", 2), ("B", 5), ("E", 3)],
        "D": [("B", 10), ("E", 4), ("F", 11)],
        "E": [("C", 3), ("D", 4), ("F", 7)],
        "F": [("D", 11), ("E", 7)],
    }


def print_graph(graph: Graph) -> None:
    """Виводить граф у вигляді списку суміжності."""
    print("Граф (список суміжності):")
    for vertex, neighbors in graph.items():
        neighbors_str = ", ".join(f"{n}({w})" for n, w in neighbors)
        print(f"  {vertex}: [{neighbors_str}]")


def print_results(distances: dict[str, float], start: str) -> None:
    """Виводить найкоротші відстані від початкової вершини до кожної іншої."""
    print(f"\nНайкоротші відстані від вершини '{start}':")
    print("-" * 35)
    for vertex, dist in sorted(distances.items()):
        dist_str = str(dist) if dist != float("inf") else "недосяжна"
        print(f"  {start} -> {vertex}: {dist_str}")
    print("-" * 35)


if __name__ == "__main__":
    weighted_graph = build_graph()
    print_graph(weighted_graph)

    start_vertex = "A"
    shortest_distances = dijkstra(weighted_graph, start_vertex)
    print_results(shortest_distances, start_vertex)
