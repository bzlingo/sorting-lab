def insertion_sort(arr):
    a = arr.copy()
    comparisons = 0

    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0:
            comparisons += 1
            if a[j] > key:
                a[j + 1] = a[j]
                j -= 1
            else:
                break
        a[j + 1] = key

    return a, comparisons


def test_insertion_sort():
    # test inputs for insertion sort
    tests = [
        ("sorted", 10, list(range(1, 11))),
        ("reversed", 10, list(range(10, 0, -1))),
        ("random", 10, [38, 27, 43, 3, 9, 82, 10, 15, 64, 51]),
        ("sorted", 1000, list(range(1, 1001))),
        ("reversed", 1000, list(range(1000, 0, -1))),
    ]

    print("\n--- Insertion Sort Test Inputs ---")
    for kind, n, data in tests:
        sorted_arr, comps = insertion_sort(data)
        preview = sorted_arr if n == 10 else f"[{sorted_arr[0]}, ..., {sorted_arr[-1]}]"
        print(f"{kind:<10} | n={n:<4} | comparisons={comps:<7} | result={preview}")


if __name__ == "__main__":
    test_insertion_sort()