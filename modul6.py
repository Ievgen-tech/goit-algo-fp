# Завдання 6. Жадібні алгоритми та динамічне програмування
# Вибір їжі з найбільшою калорійністю в межах бюджету.

items = {
    "pizza":     {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog":   {"cost": 30, "calories": 200},
    "pepsi":     {"cost": 10, "calories": 100},
    "cola":      {"cost": 15, "calories": 220},
    "potato":    {"cost": 25, "calories": 350},
}


# Тип одного елемента меню
MenuItem = dict[str, int]
Menu = dict[str, MenuItem]


def greedy_algorithm(menu: Menu, budget: int) -> tuple[list[str], int]:
    """
    Жадібний алгоритм вибору страв за найкращим співвідношенням калорії/вартість.

    На кожному кроці обирає найвигіднішу доступну страву, доки вистачає бюджету.
    Не гарантує глобального оптимуму, але працює швидко — O(n log n).

    :param menu: словник страв з вартістю та калорійністю
    :param budget: максимальний бюджет
    :return: список обраних страв та їхня сумарна калорійність
    """
    # Сортуємо страви за спаданням відношення калорій до вартості
    sorted_items = sorted(
        menu.items(),
        key=lambda item: item[1]["calories"] / item[1]["cost"],
        reverse=True,
    )

    chosen: list[str] = []
    total_calories = 0
    remaining = budget

    for name, data in sorted_items:
        if data["cost"] <= remaining:
            chosen.append(name)
            total_calories += data["calories"]
            remaining -= data["cost"]

    return chosen, total_calories


def dynamic_programming(menu: Menu, budget: int) -> tuple[list[str], int]:
    """
    Алгоритм динамічного програмування для задачі про рюкзак (0/1 knapsack).

    Гарантує оптимальний результат. Будує таблицю dp[i][w] — максимальна
    калорійність для перших i страв і бюджету w. Складність O(n * budget).

    :param menu: словник страв з вартістю та калорійністю
    :param budget: максимальний бюджет
    :return: список обраних страв та їхня сумарна калорійність
    """
    names = list(menu.keys())
    costs = [menu[n]["cost"] for n in names]
    calories = [menu[n]["calories"] for n in names]
    n = len(names)

    # dp[i][w] — максимальна калорійність при i стравах і бюджеті w
    dp = [[0] * (budget + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        cost = costs[i - 1]
        cal = calories[i - 1]
        for w in range(budget + 1):
            # Не беремо страву i
            dp[i][w] = dp[i - 1][w]
            # Беремо страву i, якщо вона вміщується в бюджет
            if cost <= w and dp[i - 1][w - cost] + cal > dp[i][w]:
                dp[i][w] = dp[i - 1][w - cost] + cal

    # Відновлення набору страв через зворотній прохід таблиці
    chosen: list[str] = []
    w = budget
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            chosen.append(names[i - 1])
            w -= costs[i - 1]

    total_calories = dp[n][budget]
    return chosen, total_calories


def print_result(method: str, chosen: list[str], total: int, budget: int, menu: Menu) -> None:
    """Виводить результат у читабельному форматі."""
    spent = sum(menu[name]["cost"] for name in chosen)
    print(f"\n{method}")
    print("-" * 40)
    print(f"  Обрані страви:   {', '.join(chosen)}")
    print(f"  Калорійність:    {total} ккал")
    print(f"  Витрачено:       {spent} / {budget} грн")


if __name__ == "__main__":
    max_budget = 100

    print(f"Бюджет: {max_budget} грн")

    greedy_chosen, greedy_cal = greedy_algorithm(items, max_budget)
    print_result("Жадібний алгоритм", greedy_chosen, greedy_cal, max_budget, items)

    dp_chosen, dp_cal = dynamic_programming(items, max_budget)
    print_result("Динамічне програмування", dp_chosen, dp_cal, max_budget, items)
