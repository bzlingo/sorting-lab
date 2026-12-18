import sys

sys.setrecursionlimit(10000)  # sorted / reversed input at n = 1000 recurses ~n deep


def partition(a, low, high, comps):
    """The section's partition: pivot = first element a[low].

    i scans right while a[i] <= pivot, j scans left while a[j] > pivot.
    When both stop and i < j, swap them. When they cross, swap the pivot
    into position j. Returns j (the pivot's final index).
    comps is a one-item list used as a shared comparison counter.
    """
    pivot = a[low]
    i, j = low, high + 1

    while True:
        # move i right while a[i] <= pivot
        i += 1
        while i <= high:
            comps[0] += 1
            if a[i] <= pivot:
                i += 1
            else:
                break

        # move j left while a[j] > pivot (stops at low at the latest)
        j -= 1
        while True:
            comps[0] += 1
            if a[j] > pivot:
                j -= 1
            else:
                break

        if i < j:
            a[i], a[j] = a[j], a[i]
        else:
            break

    a[low], a[j] = a[j], a[low]
    return j


def quick_sort(arr, trace=False):
    """Returns (sorted copy, number of comparisons). Input is not modified.

    trace=True prints the array after every partition, with the pivot's
    final position marked.
    """
    a = arr.copy()
    comps = [0]

    def _sort(low, high):
        if low < high:
            p = partition(a, low, high, comps)
            if trace:
                print(f"pivot {a[p]:>4} placed at index {p} -> {a}")
            _sort(low, p - 1)
            _sort(p + 1, high)

    _sort(0, len(a) - 1)
    return a, comps[0]


def run_quick_sort_demo():
    tests = [
        ("sorted", list(range(1, 11))),
        ("reversed", list(range(10, 0, -1))),
        ("random", [38, 27, 43, 3, 9, 82, 10, 15, 64, 51]),
    ]
    for kind, data in tests:
        print(f"=== Quick sort trace: {kind} n={len(data)} ===")
        print(f"start {data}")
        res, comps = quick_sort(data, trace=True)
        print(f"Result: {res} | Comparisons: {comps}\n")

    print("=== Comparison counts: slow case ===")
    for n in (10, 100, 1000):
        for kind, data in (("sorted", list(range(1, n + 1))),
                           ("reversed", list(range(n, 0, -1)))):
            _, comps = quick_sort(data)
            print(f"{kind:<9} n={n:<5} comparisons = {comps:<8} (n^2/2 = {n * n // 2})")


if __name__ == "__main__":
    run_quick_sort_demo()


"""
quick sort summary

time complexity:
  - best/average case:  theta(n log n)   T(n) = 2T(n/2) + theta(n)
  - worst case:         theta(n^2)       T(n) = T(n-1) + theta(n)

space complexity:
  - in-place partitioning; recursion stack is O(log n) on average, O(n) worst case

notes:
  - pivot = first element, so the partition is unbalanced (sizes 0 and m-1)
    whenever the first element is the smallest or largest of its sub-array
  - slow case: SORTED input (pivot is the minimum every time) and also
    REVERSED input (pivot is the maximum). Every partition peels off one
    element, so there are n levels of work that shrinks by only 1 each time
  - not stable (the swaps can reorder equal elements)

when to use quick sort:
  - random / unordered data, where it is usually the fastest comparison sort
  - memory matters (in-place)

when NOT to use quick sort:
  - input that is already sorted or reversed (with first-element pivot)
  - you need a guaranteed n log n worst case, or stability -> merge sort
"""
