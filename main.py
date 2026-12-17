import random
import sys
from insertion_sort import insertion_sort
from merge_sort import merge_sort
from quick_sort import quick_sort
from counting_sort import counting_sort
from radix_sort import radix_sort

sys.setrecursionlimit(2000)


def generate_array(kind, n):
    if kind == "sorted":
        return list(range(1, n + 1))
    if kind == "reversed":
        return list(range(n, 0, -1))
    return random.sample(range(1, n * 10), n)


def run_tests():
    print("\nInsertion Sort")
    ins_tests = [
        ("sorted", [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]),
        ("reversed", [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]),
        ("random", [38, 27, 43, 3, 9, 82, 10, 15, 64, 51]),
        ("sorted", list(range(1, 1001))),
        ("reversed", list(range(1000, 0, -1))),
    ]
    for kind, data in ins_tests:
        res, comps = insertion_sort(data)
        n = len(data)
        out = res if n <= 10 else f"[{res[0]}, ..., {res[-1]}]"
        print(f"  {kind:<10} n={n:<4} comps={comps:<7} {out}")

    print("\nMerge Sort")
    merge_tests = [
        ("n=8", [9, 3, 7, 5, 6, 4, 8, 2]),
        ("sorted", [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]),
        ("reversed", [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]),
        ("random", [38, 27, 43, 3, 9, 82, 10, 15, 64, 51]),
    ]
    for kind, data in merge_tests:
        res, comps = merge_sort(data)
        print(f"  {kind:<10} n={len(data):<4} comps={comps:<7} {res}")

    print("\nQuick Sort")
    quick_tests = [
        ("main", [10, 16, 8, 12, 15, 6, 3, 9, 5]),
        ("q3", [50, 70, 20, 90, 40, 30]),
    ]
    for kind, data in quick_tests:
        res, comps = quick_sort(data)
        print(f"  {kind:<10} n={len(data):<4} comps={comps:<7} {res}")

    print("\nCounting Sort")
    counting_sort([4, 1, 3, 4, 0, 2, 1, 4])

    print("\nRadix Sort")
    radix_sort([170, 45, 75, 90, 802, 24, 2, 66])


def run_results_table():
    algorithms = [
        ("Insertion", insertion_sort),
        ("Merge", merge_sort),
        ("Quick", quick_sort),
    ]
    print(f"\n{'Algorithm':<12} {'Input':<10} {'n':<6} Comparisons")
    print("-" * 44)
    for n in [10, 100, 1000]:
        for kind in ["sorted", "reversed", "random"]:
            data = generate_array(kind, n)
            for name, func in algorithms:
                _, comps = func(data)
                print(f"{name:<12} {kind:<10} {n:<6} {comps}")


def main():
    while True:
        print("\nSorting Lab")
        print("1. Run test inputs")
        print("2. Results table (n = 10, 100, 1000)")
        print("3. Custom array")
        print("0. Exit")
        choice = input("Choice: ").strip()

        if choice == "0":
            break
        elif choice == "1":
            run_tests()
        elif choice == "2":
            run_results_table()
        elif choice == "3":
            raw = input("Enter numbers separated by spaces: ")
            arr = [int(x) for x in raw.split()]
            for name, func in [
                ("Insertion", insertion_sort),
                ("Merge", merge_sort),
                ("Quick", quick_sort),
            ]:
                res, comps = func(arr)
                print(f"  {name:<10} {res} ({comps} comparisons)")
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()