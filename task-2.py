import heapq


def merge_k_lists(lists):
    # Використовуємо heapq.merge, який ефективно об'єднує відсортовані ітератори
    # Це і є реалізація злиття k списків "під капотом"
    return list(heapq.merge(*lists))


# Тестування додаткового завдання
lists = [[1, 4, 5], [1, 3, 4], [2, 6]]
merged_list = merge_k_lists(lists)
print("Відсортований список:", merged_list)
