import random
from insertion_sort import insertion_sort
from merge_sort import merge_sort
from quick_sort import quick_sort
from counting_sort import counting_sort
from radix_sort import radix_sort


def generate_array(kind, n):
    if kind == "sorted":
        return list(range(1, n + 1))
    elif kind == "reversed":
        return list(range(n, 0, -1))
    return random.sample(range(1, n * 10), n)


def run_tests():
    print("\n=== Test Inputs ===")

    # 1. Insertion sort (n=10 & n=1000)
    print("\n[Insertion Sort]")
    ins_tests = [
        ("sorted", 10, list(range(1, 11))),
        ("reversed", 10, list(range(10, 0, -1))),
        ("random", 10, [38, 27, 43, 3, 9, 82, 10, 15, 64, 51]),
        ("sorted", 1000, list(range(1, 1001))),
        ("reversed", 1000, list(range(1000, 0, -1))),
    ]
    for kind, n, data in ins_tests:
        res, comps = insertion_sort(data)
        preview = res if n == 10 else f"[{res[0]}, ..., {res[-1]}]"
        print(f"  {kind:<10} n={n:<4} | comparisons={comps:<7} | result={preview}")

    # 2. Merge sort (n=10)
    print("\n[Merge Sort]")
    for kind, data in [
        ("sorted", list(range(1, 11))),
        ("reversed", list(range(10, 0, -1))),
        ("random", [38, 27, 43, 3, 9, 82, 10, 15, 64, 51]),
    ]:
        res, comps = merge_sort(data)
        print(f"  {kind:<10} n=10   | comparisons={comps:<7} | result={res}")

    # 3. Counting sort (k=4)
    print("\n[Counting Sort]")
    counting_sort([4, 1, 3, 4, 0, 2, 1, 4])

    # 4. Radix sort
    print("\n[Radix Sort]")
    radix_sort([170, 45, 75, 90, 802, 24, 2, 66])


def run_results_table():
    algorithms = [
        ("Insertion", insertion_sort),
        ("Merge", merge_sort),
        ("Quick", quick_sort),
    ]
    print(f"\n{'Algorithm':<12} | {'Input':<10} | {'n':<5} | {'Comparisons'}")
    print("-" * 46)
    for n in [10, 100, 1000]:
        for kind in ["sorted", "reversed", "random"]:
            data = generate_array(kind, n)
            for name, func in algorithms:
                _, comps = func(data)
                print(f"{name:<12} | {kind:<10} | {n:<5} | {comps}")


def main():
    while True:
        print("\n=== Sorting Lab ===")
        print("1. Run Test Inputs")
        print("2. Run Results Table (n = 10, 100, 1000)")
        print("3. Custom Array")
        print("0. Exit")
        choice = input("Choose: ").strip()

        if choice == "0":
            break
        elif choice == "1":
            run_tests()
        elif choice == "2":
            run_results_table()
        elif choice == "3":
            raw = input("Enter numbers separated by spaces: ")
            arr = [int(x) for x in raw.split()]
            res, comps = insertion_sort(arr)
            print(f"Insertion Sort -> {res} ({comps} comparisons)")
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()