"""Завдання 7. Використання методу Монте-Карло."""

import random
from pathlib import Path

import matplotlib.pyplot as plt
import matplotlib.ticker as mticker

# Кількість кидків для симуляції
NUM_ROLLS = 1_000_000

# Аналітичні ймовірності (кількість комбінацій / 36)
ANALYTICAL: dict[int, float] = {
    2:  1 / 36,
    3:  2 / 36,
    4:  3 / 36,
    5:  4 / 36,
    6:  5 / 36,
    7:  6 / 36,
    8:  5 / 36,
    9:  4 / 36,
    10: 3 / 36,
    11: 2 / 36,
    12: 1 / 36,
}


def simulate_rolls(num_rolls: int) -> dict[int, int]:
    """
    Симулює кидки двох кубиків і підраховує частоту кожної суми.

    :param num_rolls: кількість кидків
    :return: словник {сума: кількість появ}
    """
    counts: dict[int, int] = {s: 0 for s in range(2, 13)}
    for _ in range(num_rolls):
        roll = random.randint(1, 6) + random.randint(1, 6)
        counts[roll] += 1
    return counts


def compute_probabilities(counts: dict[int, int], num_rolls: int) -> dict[int, float]:
    """
    Обчислює ймовірність кожної суми за результатами симуляції.

    :param counts: словник {сума: кількість появ}
    :param num_rolls: загальна кількість кидків
    :return: словник {сума: ймовірність}
    """
    return {s: count / num_rolls for s, count in counts.items()}


def print_comparison_table(mc_probs: dict[int, float]) -> None:
    """Виводить таблицю порівняння Монте-Карло та аналітичних ймовірностей."""
    print(f"\nСимуляція: {NUM_ROLLS:,} кидків\n")
    print(f"{'Сума':>5}  {'Монте-Карло':>13}  {'Аналітично':>13}  {'Відхилення':>12}")
    print("-" * 50)
    for s in range(2, 13):
        mc = mc_probs[s]
        an = ANALYTICAL[s]
        diff = mc - an
        print(f"{s:>5}  {mc * 100:>11.2f}%  {an * 100:>11.2f}%  {diff * 100:>+11.4f}%")
    print("-" * 50)


def plot_comparison(mc_probs: dict[int, float], output_path: Path | None = None) -> None:
    """
    Будує стовпчастий графік порівняння Монте-Карло та аналітичних ймовірностей.

    :param mc_probs: ймовірності з симуляції
    :param output_path: шлях для збереження зображення (None — не зберігати)
    """
    sums = list(range(2, 13))
    mc_vals = [mc_probs[s] * 100 for s in sums]
    an_vals = [ANALYTICAL[s] * 100 for s in sums]

    x = range(len(sums))
    bar_width = 0.35

    fig, ax = plt.subplots(figsize=(10, 6))

    bars_mc = ax.bar(
        [i - bar_width / 2 for i in x],
        mc_vals,
        width=bar_width,
        label=f"Монте-Карло ({NUM_ROLLS:,} кидків)",
        color="#2E86C1",
        alpha=0.85,
    )
    bars_an = ax.bar(
        [i + bar_width / 2 for i in x],
        an_vals,
        width=bar_width,
        label="Аналітично (точно)",
        color="#E67E22",
        alpha=0.85,
    )

    ax.set_title("Ймовірності сум при киданні двох кубиків\n(Монте-Карло vs Аналітично)", fontsize=14)
    ax.set_xlabel("Сума двох кубиків", fontsize=12)
    ax.set_ylabel("Імовірність (%)", fontsize=12)
    ax.set_xticks(list(x))
    ax.set_xticklabels([str(s) for s in sums])
    ax.yaxis.set_major_formatter(mticker.FormatStrFormatter("%.1f%%"))
    ax.legend(fontsize=11)
    ax.grid(axis="y", linestyle="--", alpha=0.5)

    # Підписи значень над стовпцями
    for bar in bars_mc:
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.1,
            f"{bar.get_height():.2f}%",
            ha="center", va="bottom", fontsize=7.5, color="#1A5276",
        )
    for bar in bars_an:
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.1,
            f"{bar.get_height():.2f}%",
            ha="center", va="bottom", fontsize=7.5, color="#784212",
        )

    plt.tight_layout()

    if output_path:
        fig.savefig(output_path, dpi=150)
        print(f"Графік збережено у файл: {output_path.name}")

    plt.close(fig)


def main() -> None:
    """Точка входу: запускає симуляцію, виводить таблицю і зберігає графік."""
    roll_counts = simulate_rolls(NUM_ROLLS)
    probabilities = compute_probabilities(roll_counts, NUM_ROLLS)

    print_comparison_table(probabilities)

    output = Path(__file__).parent / "modul7_monte_carlo.png"
    plot_comparison(probabilities, output_path=output)


if __name__ == "__main__":
    main()
