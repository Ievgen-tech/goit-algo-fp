# Завдання 2. Рекурсія. Створення фрактала "дерево Піфагора" за допомогою рекурсії.
# Програма візуалізує дерево Піфагора та дозволяє користувачу задати рівень рекурсії.

from __future__ import annotations

import argparse
import sys
from typing import Tuple

import matplotlib.pyplot as plt
from matplotlib.axes import Axes
from matplotlib.patches import Polygon

Point = Tuple[float, float]


def read_recursion_level() -> int:
    """
    Зчитує рівень рекурсії.

    Варіанти запуску:
    - python modul2.py 7
    - python modul2.py  (далі запит через input)
    """
    parser = argparse.ArgumentParser(description="Фрактал: дерево Піфагора")
    parser.add_argument("level", nargs="?", type=int, default=None, help="Рівень рекурсії (>= 0)")
    args = parser.parse_args()

    if args.level is not None:
        if args.level < 0:
            print("Помилка: рівень рекурсії має бути >= 0")
            sys.exit(1)
        return args.level

    while True:
        try:
            level = int(input("Введіть рівень рекурсії (рекомендовано 4-10): "))
            if level < 0:
                print("Рівень рекурсії має бути >= 0")
                continue
            return level
        except ValueError:
            print("Будь ласка, введіть ціле число.")


def draw_pythagoras_tree(ax: Axes, p0: Point, p1: Point, level: int, max_level: int) -> None:
    """
    Рекурсивно будує дерево Піфагора.

    p0 -> p1: нижня сторона поточного квадрата.
    Алгоритм:
    1) будуємо квадрат на p0->p1;
    2) на верхній стороні квадрата знаходимо вершину прямокутного рівнобедреного трикутника;
    3) рекурсивно будуємо лівий і правий дочірні квадрати.
    """
    if level < 0:
        return

    # Вектор основи квадрата
    dx = p1[0] - p0[0]
    dy = p1[1] - p0[1]

    # Перпендикуляр (поворот на +90 градусів)
    px = -dy
    py = dx

    # Вершини квадрата
    p2: Point = (p1[0] + px, p1[1] + py)
    p3: Point = (p0[0] + px, p0[1] + py)

    # Темно-зелений контур без заливки
    ratio = (max_level - level) / max_level if max_level > 0 else 0.0
    color = (0.0, 0.25 + 0.5 * (1 - ratio), 0.05)
    line_width = max(0.5, 1.8 - 0.12 * (max_level - level))

    square = Polygon([p0, p1, p2, p3], closed=True, edgecolor=color, facecolor="none", linewidth=line_width)
    ax.add_patch(square)

    if level == 0:
        return

    # Вершина трикутника 45-45-90 над верхньою стороною (p3 -> p2)
    # Формула для вершини (apex):
    # apex = p3 + ((dx - dy)/2, (dy + dx)/2)
    apex: Point = (
        p3[0] + (dx - dy) / 2,
        p3[1] + (dy + dx) / 2,
    )

    # Рекурсія: два дочірні квадрати
    draw_pythagoras_tree(ax, p3, apex, level - 1, max_level)
    draw_pythagoras_tree(ax, apex, p2, level - 1, max_level)


def main() -> None:
    level = read_recursion_level()

    _, ax = plt.subplots(figsize=(10, 10))
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title(f"Дерево Піфагора (рівень рекурсії: {level})", color="#1b5e20", fontsize=14)

    # Стартова основа кореневого квадрата
    base = 1.0
    p0: Point = (-base / 2, -1.8)
    p1: Point = (base / 2, -1.8)

    draw_pythagoras_tree(ax, p0, p1, level, level)

    ax.relim()
    ax.autoscale_view()
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
