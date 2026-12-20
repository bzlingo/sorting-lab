import sys

sys.setrecursionlimit(10000)


def partition(a, low, high):
    pivot = a[low]
    i = low + 1
    j = high
    comps = 0

    while True:
        while i <= high:
            comps += 1
            if a[i] <= pivot:
                i += 1
            else:
                break

        while True:
            comps += 1
            if a[j] > pivot:
                j -= 1
            else:
                break

        if i < j:
            a[i], a[j] = a[j], a[i]
            i += 1
            j -= 1
        else:
            break

    a[low], a[j] = a[j], a[low]
    return j, comps


def sort(a, low, high, trace):
    if low >= high:
        return 0

    p, comps = partition(a, low, high)
    if trace:
        print(f"pivot {a[p]} placed at index {p} -> {a}")

    comps += sort(a, low, p - 1, trace)
    comps += sort(a, p + 1, high, trace)
    return comps


def quick_sort(arr, trace=False):
    a = arr.copy()
    comps = sort(a, 0, len(a) - 1, trace)
    return a, comps
