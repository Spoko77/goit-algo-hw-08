"""
Завдання 3
Є декілька мережевих кабелів різної довжини, їх потрібно об'єднати по два
за раз в один кабель, використовуючи з'єднувачі, у порядку, який призведе
до найменших витрат. Витрати на з'єднання двох кабелів дорівнюють їхній
сумі довжин, а загальні витрати дорівнюють сумі з'єднання всіх кабелів.

Знайти порядок об'єднання, який мінімізує загальні витрати.
"""

import heapq


def min_cost_to_connect(cables):
    if len(cables) <= 1:
        return 0

    heap = list(cables)
    heapq.heapify(heap)
    total = 0

    while len(heap) > 1:
        a = heapq.heappop(heap)
        b = heapq.heappop(heap)
        cost = a + b
        total += cost
        print(f"  з'єднуємо {a} + {b} = {cost} (загальні витрати: {total})")
        heapq.heappush(heap, cost)

    return total


def main():
    cables = [4, 3, 2, 6]
    print(f"Кабелі: {cables}")
    print("Кроки об'єднання:")
    result = min_cost_to_connect(cables)
    print(f"\nМінімальні загальні витрати: {result}")

    # Ще один приклад
    print("\n" + "-" * 40)
    cables2 = [8, 4, 6, 12, 1, 3]
    print(f"Кабелі: {cables2}")
    print("Кроки об'єднання:")
    result2 = min_cost_to_connect(cables2)
    print(f"\nМінімальні загальні витрати: {result2}")


if __name__ == "__main__":
    main()
