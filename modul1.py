# Завдання 1. Структури даних. Сортування. Робота з однозв'язним списком.
# Реалізація:
#   - реверсування однозв'язного списку (зміна посилань між вузлами)
#   - сортування злиттям для однозв'язного списку
#   - об'єднання двох відсортованих однозв'язних списків в один відсортований

from __future__ import annotations
from typing import Any, Optional


# ─────────────────────────────────────────────
# Базові структури даних
# ─────────────────────────────────────────────

class Node:
    """Вузол однозв'язного списку. Зберігає значення та посилання на наступний вузол."""

    def __init__(self, data: Any) -> None:
        self.data: Any = data
        self.next: Optional[Node] = None  # посилання на наступний вузол (None — кінець списку)


class LinkedList:
    """Однозв'язний список із базовими операціями."""

    def __init__(self) -> None:
        self.head: Optional[Node] = None  # перший вузол списку

    def append(self, data: Any) -> None:
        """Додає новий вузол із значенням data в кінець списку."""
        new_node = Node(data)
        if not self.head:
            # Список порожній — новий вузол стає головою
            self.head = new_node
            return
        # Доходимо до останнього вузла та приєднуємо новий
        current: Node = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def to_list(self) -> list[Any]:
        """Повертає всі значення списку у вигляді звичайного списку Python."""
        result: list[Any] = []
        current: Optional[Node] = self.head
        while current:
            result.append(current.data)
            current = current.next
        return result

    def __str__(self) -> str:
        """Рядкове представлення списку у форматі: 1 -> 2 -> 3."""
        return " -> ".join(str(x) for x in self.to_list())


# ─────────────────────────────────────────────
# Завдання 1: Реверсування однозв'язного списку
# ─────────────────────────────────────────────

def reverse(linked_list: LinkedList) -> LinkedList:
    """
    Реверсує однозв'язний список, змінюючи посилання між вузлами.

    Алгоритм: проходимо список і на кожному кроці «перевертаємо» стрілку
    поточного вузла назад (на попередній вузол), зберігаючи три вказівники:
    prev, current, next_node.

    Часова складність: O(n).
    Просторова складність: O(1) — без додаткової пам'яті.
    """
    prev: Optional[Node] = None
    current: Optional[Node] = linked_list.head

    while current:
        next_node: Optional[Node] = current.next  # зберігаємо наступний, щоб не втратити
        current.next = prev                        # перевертаємо посилання
        prev = current                             # зсуваємо prev вперед
        current = next_node                        # зсуваємо current вперед

    linked_list.head = prev  # новою головою стає колишній хвіст
    return linked_list


# ─────────────────────────────────────────────
# Завдання 2: Сортування злиттям
# ─────────────────────────────────────────────

def merge_sort(linked_list: LinkedList) -> LinkedList:
    """
    Сортує однозв'язний список методом злиття (merge sort).

    Часова складність: O(n log n).
    Просторова складність: O(log n) — стек рекурсії.
    """
    linked_list.head = _merge_sort(linked_list.head)
    return linked_list


def _merge_sort(head: Optional[Node]) -> Optional[Node]:
    """
    Рекурсивна функція сортування злиттям для вузлів списку.

    Базовий випадок: список із 0 або 1 елементів вже відсортований.
    Інакше: ділимо список навпіл, рекурсивно сортуємо кожну половину,
    потім зливаємо два відсортованих підсписки.
    """
    # Базовий випадок: порожній список або єдиний вузол
    if not head or not head.next:
        return head

    # Знаходимо середній вузол і розрізаємо список на дві половини
    mid: Node = _get_middle(head)
    right_half: Optional[Node] = mid.next
    mid.next = None  # розриваємо список

    # Рекурсивно сортуємо ліву та праву половини
    left: Optional[Node] = _merge_sort(head)
    right: Optional[Node] = _merge_sort(right_half)

    # Зливаємо дві відсортовані половини
    return _merge_sorted(left, right)


def _get_middle(head: Node) -> Node:
    """
    Повертає середній вузол списку за алгоритмом «черепаха і заєць»:
    slow рухається на 1 крок, fast — на 2. Коли fast досягає кінця,
    slow знаходиться посередині.
    """
    slow: Node = head
    fast: Optional[Node] = head.next

    while fast and fast.next:
        # Поки fast існує (2 кроки попереду), slow.next гарантовано не None
        assert slow.next is not None
        slow = slow.next
        fast = fast.next.next

    return slow


# ─────────────────────────────────────────────
# Завдання 3: Злиття двох відсортованих списків
# ─────────────────────────────────────────────

def merge_two_sorted_lists(list1: LinkedList, list2: LinkedList) -> LinkedList:
    """
    Об'єднує два відсортованих однозв'язних списки в один відсортований список.

    Часова складність: O(n + m), де n і m — довжини вхідних списків.
    Просторова складність: O(1) — вузли не копіюються, лише переставляються посилання.
    """
    result = LinkedList()
    result.head = _merge_sorted(list1.head, list2.head)
    return result


def _merge_sorted(left: Optional[Node], right: Optional[Node]) -> Optional[Node]:
    """
    Зливає два відсортованих підсписки вузлів в один відсортований підсписок.

    Використовує фіктивний вузол (dummy) для спрощення логіки на початку списку.
    На кожному кроці вибирає менший з двох поточних вузлів і додає його до результату.
    """
    dummy: Node = Node(0)  # допоміжний вузол — голова результату перед першим реальним
    current: Node = dummy

    while left and right:
        if left.data <= right.data:
            current.next = left  # приєднуємо менший вузол
            left = left.next
        else:
            current.next = right
            right = right.next
        # current.next щойно отримав не-None значення (left або right були не-None у while)
        assert current.next is not None
        current = current.next

    # Приєднуємо залишок того списку, який ще не вичерпано
    current.next = left if left else right

    return dummy.next  # повертаємо реальну голову (пропускаємо dummy)


# ─────────────────────────────────────────────
# Демонстрація роботи
# ─────────────────────────────────────────────

if __name__ == "__main__":
    # --- Реверсування ---
    ll = LinkedList()
    for val in [1, 2, 3, 4, 5]:
        ll.append(val)
    print("Оригінальний список:", ll)
    reverse(ll)
    print("Після реверсування: ", ll)

    print()

    # --- Сортування злиттям ---
    unsorted = LinkedList()
    for val in [4, 2, 7, 1, 9, 3]:
        unsorted.append(val)
    print("Невідсортований список:", unsorted)
    merge_sort(unsorted)
    print("Після сортування:      ", unsorted)

    print()

    # --- Об'єднання двох відсортованих списків ---
    sorted1 = LinkedList()
    for val in [1, 3, 5, 7]:
        sorted1.append(val)

    sorted2 = LinkedList()
    for val in [2, 4, 6, 8]:
        sorted2.append(val)

    print("Список 1:", sorted1)
    print("Список 2:", sorted2)
    merged = merge_two_sorted_lists(sorted1, sorted2)
    print("Об'єднаний список:", merged)
