import random
from insertion_sort import insertion_sort
from merge_sort import merge_sort
from quick_sort import quick_sort
from counting_sort import counting_sort
from radix_sort import radix_sort


def generate_array(kind, n, rng=None):
    if kind == "sorted":
        return list(range(1, n + 1))
    if kind == "reversed":
        return list(range(n, 0, -1))
    source = rng if rng is not None else random
    return source.sample(range(1, n * 10), n)


def theory_label(algo, kind, n):
    if algo == "Insertion":
        if kind == "sorted":
            return f"n-1 = {n - 1} (Theta(n))"
        if kind == "reversed":
            return f"n(n-1)/2 = {n * (n - 1) // 2} (Theta(n^2))"
        return "Theta(n^2)"
    if algo == "Merge":
        return "2T(n/2)+n (Theta(n log n))"
    if algo == "Quick":
        if kind in ("sorted", "reversed"):
            return "T(n-1)+n (Theta(n^2))"
        return "Theta(n log n)"
    return ""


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
    res, comps = merge_sort([9, 3, 7, 5, 6, 4, 8, 2], trace_merges=True)
    print(f"  {'n=8':<10} n=8    comps={comps:<7} {res}")
    for kind, data in [
        ("sorted", [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]),
        ("reversed", [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]),
        ("random", [38, 27, 43, 3, 9, 82, 10, 15, 64, 51]),
    ]:
        res, comps = merge_sort(data)
        print(f"  {kind:<10} n={len(data):<4} comps={comps:<7} {res}")

    print("\nQuick Sort")
    for kind, data in [
        ("main", [10, 16, 8, 12, 15, 6, 3, 9, 5]),
        ("q3", [50, 70, 20, 90, 40, 30]),
        ("sorted", [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]),
        ("reversed", [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]),
        ("random", [38, 27, 43, 3, 9, 82, 10, 15, 64, 51]),
    ]:
        print(f"  [{kind}]")
        res, comps = quick_sort(data, trace=True)
        print(f"  {kind:<10} n={len(data):<4} comps={comps:<7} {res}")

    print("\nCounting Sort")
    counting_sort([4, 1, 3, 4, 0, 2, 1, 4])

    print("\nRadix Sort")
    radix_sort([170, 45, 75, 90, 802, 24, 2, 66])


def run_results_table():
    rng = random.Random(1)
    algorithms = [
        ("Insertion", insertion_sort),
        ("Merge", merge_sort),
        ("Quick", quick_sort),
    ]
    print(f"\n{'Algorithm':<12} {'Input':<10} {'n':<6} {'Comparisons':<12} Theory / Theta")
    print("-" * 74)
    for n in [10, 100, 1000]:
        for kind in ["sorted", "reversed", "random"]:
            data = generate_array(kind, n, rng)
            for name, func in algorithms:
                _, comps = func(data)
                theory = theory_label(name, kind, n)
                print(f"{name:<12} {kind:<10} {n:<6} {comps:<12} {theory}")


def run_custom_or_generated():
    print("\n1. Type your own numbers")
    print("2. Generate array (sorted / reversed / random)")
    sub = input("Choice: ").strip()

    if sub == "1":
        raw = input("Enter numbers separated by spaces: ").strip()
        if not raw:
            print("No numbers entered.")
            return
        try:
            arr = [int(x) for x in raw.split()]
        except ValueError:
            print("Invalid input: please enter integers only.")
            return
    elif sub == "2":
        kind = input("Kind (sorted / reversed / random): ").strip().lower()
        if kind not in ("sorted", "reversed", "random"):
            print("Invalid kind.")
            return
        try:
            n = int(input("Size n: ").strip())
            if n <= 0:
                print("Size must be positive.")
                return
        except ValueError:
            print("Invalid size: please enter an integer.")
            return
        arr = generate_array(kind, n)
        print(f"Generated: {arr if n <= 20 else f'[{arr[0]}, ..., {arr[-1]}] (n={n})'}")
    else:
        print("Invalid choice.")
        return

    for name, func in [
        ("Insertion", insertion_sort),
        ("Merge", merge_sort),
        ("Quick", quick_sort),
    ]:
        res, comps = func(arr)
        preview = res if len(res) <= 20 else f"[{res[0]}, ..., {res[-1]}]"
        print(f"  {name:<10} {preview} ({comps} comparisons)")

    if len(arr) > 20:
        print("\nSkipped Counting/Radix Sort (array size > 20, trace output too long).")
    else:
        if any(x < 0 for x in arr):
            print("\nSkipped Counting Sort (array contains negative numbers).")
        else:
            print("\nCounting Sort")
            counting_sort(arr)
        print("\nRadix Sort")
        radix_sort(arr)


def main():
    while True:
        print("\nSorting Lab")
        print("1. Run test inputs")
        print("2. Results table (n = 10, 100, 1000)")
        print("3. Custom or generated array")
        print("0. Exit")
        choice = input("Choice: ").strip()

        if choice == "0":
            break
        elif choice == "1":
            run_tests()
        elif choice == "2":
            run_results_table()
        elif choice == "3":
            run_custom_or_generated()
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()