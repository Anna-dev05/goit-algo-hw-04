import random
import timeit
from typing import List, Callable
import sys
import heapq


# -------------------------
# Алгоритм 1: Insertion Sort
# -------------------------
def insertion_sort(arr: List[int]) -> List[int]:
    a = arr[:]  # працюємо з копією
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a


# -------------------------
# Алгоритм 2: Merge Sort
# -------------------------
def merge(left: List[int], right: List[int]) -> List[int]:
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def merge_sort(arr: List[int]) -> List[int]:
    if len(arr) <= 1:
        return arr[:]
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)


# -------------------------
# Алгоритм 3: Timsort 
# -------------------------
def timsort(arr: List[int]) -> List[int]:
    return sorted(arr)


# -------------------------
# Генерація наборів даних
# -------------------------
def make_random(n: int) -> List[int]:
    return [random.randint(0, n) for _ in range(n)]


def make_sorted(n: int) -> List[int]:
    return list(range(n))


def make_reversed(n: int) -> List[int]:
    return list(range(n, 0, -1))


def make_nearly_sorted(n: int, swaps: int = 10) -> List[int]:
    a = list(range(n))
    swaps = min(swaps, n // 2 if n > 1 else 0)
    for _ in range(swaps):
        i = random.randrange(n)
        j = random.randrange(n)
        a[i], a[j] = a[j], a[i]
    return a


# -------------------------
# Бенчмарк через timeit
# -------------------------
def bench_one(fn: Callable[[List[int]], List[int]], data: List[int], number: int) -> float:
    timer = timeit.Timer(lambda: fn(data))
    return timer.timeit(number=number)


def run_benchmarks() -> None:
    random.seed(42)

    sizes_small = [200, 500, 1000]
    sizes_big = [5000, 20000]

    algorithms = [
        ("Insertion sort", insertion_sort),
        ("Merge sort", merge_sort),
        ("Timsort (sorted)", timsort),
    ]

    datasets = [
        ("Random", make_random),
        ("Sorted", make_sorted),
        ("Reversed", make_reversed),
        ("Nearly sorted", make_nearly_sorted),
    ]

    print(f"Python: {sys.version.split()[0]}")
    print("=== Benchmark (timeit) ===\n")

    print("---- Small sizes (all algorithms) ----")
    for n in sizes_small:
        print(f"\nSize n={n}")
        for name_ds, gen in datasets:
            data = gen(n)
            print(f"  Dataset: {name_ds}")
            for name_alg, fn in algorithms:
                number = 50 if n <= 500 else 20
                t = bench_one(fn, data, number=number)
                print(f"    {name_alg:16} : {t:.6f} sec (number={number})")

    print("\n\n---- Big sizes (merge vs timsort) ----")
    big_algorithms = [
        ("Merge sort", merge_sort),
        ("Timsort (sorted)", timsort),
    ]
    for n in sizes_big:
        print(f"\nSize n={n}")
        for name_ds, gen in datasets:
            data = gen(n)
            print(f"  Dataset: {name_ds}")
            for name_alg, fn in big_algorithms:
                number = 5 if n <= 5000 else 3
                t = bench_one(fn, data, number=number)
                print(f"    {name_alg:16} : {t:.6f} sec (number={number})")

    print("\n=== Conclusions (short) ===")
    print("- Insertion sort має складність O(n^2) і швидко стає повільним на великих масивах.")
    print("- Merge sort стабільно працює як O(n log n) на різних даних, але має накладні витрати (рекурсія, злиття).")
    print("- Timsort (вбудоване sorted) зазвичай швидший за чистий merge_sort,")
    print("  особливо на майже відсортованих даних, бо використовує 'runs' + вставки для малих фрагментів.")


# -------------------------
#  merge_k_lists
# -------------------------
def merge_k_lists(lists: List[List[int]]) -> List[int]:
    """
    Об'єднати k відсортованих списків у один відсортований.
    Ефективний варіант: min-heap (купа), складність ~ O(N log k)
    де N — загальна кількість елементів.
    """
    heap = []
    result = []

    for list_i, lst in enumerate(lists):
        if lst:
            heapq.heappush(heap, (lst[0], list_i, 0))  

    while heap:
        val, list_i, idx = heapq.heappop(heap)
        result.append(val)
        next_idx = idx + 1
        if next_idx < len(lists[list_i]):
            heapq.heappush(heap, (lists[list_i][next_idx], list_i, next_idx))

    return result


def demo_merge_k_lists():
    lists = [[1, 4, 5], [1, 3, 4], [2, 6]]
    merged_list = merge_k_lists(lists)
    print("\nDemo merge_k_lists:")
    print("Відсортований список:", merged_list)


if __name__ == "__main__":
    run_benchmarks()
    demo_merge_k_lists()
