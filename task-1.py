import timeit
import random

# ------- Сортування вставками (Insertion Sort)


def insertion_sort(lst):
    for i in range(1, len(lst)):
        key = lst[i]
        j = i - 1
        while j >= 0 and key < lst[j]:
            lst[j + 1] = lst[j]
            j -= 1
        lst[j + 1] = key
    return lst


# -------- Сортування злиттям (Merge Sort)


def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left_half = arr[:mid]
    right_half = arr[mid:]

    return merge(merge_sort(left_half), merge_sort(right_half))


def merge(left, right):
    merged = []
    left_index = 0
    right_index = 0

    # Спочатку об'єднуємо менші елементи
    while left_index < len(left) and right_index < len(right):
        if left[left_index] <= right[right_index]:
            merged.append(left[left_index])
            left_index += 1
        else:
            merged.append(right[right_index])
            right_index += 1

    # Якщо в лівій або правій частині залишилися елементи, додаємо їх
    while left_index < len(left):
        merged.append(left[left_index])
        left_index += 1

    while right_index < len(right):
        merged.append(right[right_index])
        right_index += 1

    return merged


# ------- Тестування та вимірювання часу (timeit)


# Функція для генерації тестових даних
def generate_data(size):
    return [random.randint(0, 10000) for _ in range(size)]


# Основна функція тестування
def test_algorithms():
    data_sizes = [100, 1000, 5000]  # Розміри масивів для тестування
    # Примітка: 10000 і більше для Insertion Sort може зайняти багато часу

    print(
        f"{'Size':<10} | {'Insertion Sort':<20} | {'Merge Sort':<20} | {'Timsort (Built-in)':<20}"
    )
    print("-" * 80)

    for size in data_sizes:
        data = generate_data(size)

        # Важливо: timeit виконує код кілька разів, тому копіюємо дані,
        # щоб сортування не відбувалося на вже відсортованому списку в наступних ітераціях timeit,
        # якщо ми використовуємо in-place сортування (хоча наші функції повертають нові списки, але про всяк випадок)

        # 1. Insertion Sort
        time_insertion = timeit.timeit(lambda: insertion_sort(data[:]), number=5)

        # 2. Merge Sort
        time_merge = timeit.timeit(lambda: merge_sort(data[:]), number=5)

        # 3. Timsort (Python's sorted)
        time_timsort = timeit.timeit(lambda: sorted(data[:]), number=5)

        print(
            f"{size:<10} | {time_insertion:<20.5f} | {time_merge:<20.5f} | {time_timsort:<20.5f}"
        )


if __name__ == "__main__":
    test_algorithms()
