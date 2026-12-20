def merge_sort(arr, trace_merges=False):
    def _sort(sub, comps):
        n = len(sub)
        if n <= 1:
            return sub[:]

        mid = n // 2
        left = _sort(sub[:mid], comps)
        right = _sort(sub[mid:], comps)

        merged = []
        i = j = 0
        while i < len(left) and j < len(right):
            comps[0] += 1
            if left[i] <= right[j]:
                merged.append(left[i])
                i += 1
            else:
                merged.append(right[j])
                j += 1

        merged.extend(left[i:])
        merged.extend(right[j:])

        if trace_merges:
            print(f"merge {left} + {right} -> {merged}")

        return merged

    comps = [0]
    sorted_arr = _sort(arr, comps)
    return sorted_arr, comps[0]


def run_merge_sort_demo():
    sample_8 = [38, 27, 43, 3, 9, 82, 10, 15]
    print("=== Merge trace (n = 8) ===")
    sorted_8, comps_8 = merge_sort(sample_8, trace_merges=True)
    print(f"Result: {sorted_8} | Comparisons: {comps_8}\n")

    tests_10 = {
        "sorted": list(range(1, 11)),
        "reversed": list(range(10, 0, -1)),
        "random": [38, 27, 43, 3, 9, 82, 10, 15, 64, 51],
    }

    print("=== n = 10 comparison counts ===")
    for kind, arr in tests_10.items():
        res, comps = merge_sort(arr)
        print(f"{kind:<8} | comparisons = {comps} | {res}")


if __name__ == "__main__":
    run_merge_sort_demo()






