def _count_by_digit(a, exp, lo):
    # Stable counting sort on one digit of (x - lo).
    # Subtracting lo (the minimum) makes every number non-negative,
    # while the array still holds the real values.
    c = [0] * 10
    for x in a:
        c[((x - lo) // exp) % 10] += 1
    for i in range(1, 10):
        c[i] += c[i - 1]
    out = [0] * len(a)
    for x in reversed(a):          # backwards keeps it stable
        d = ((x - lo) // exp) % 10
        c[d] -= 1
        out[c[d]] = x
    return out


def radix_sort(arr):
    if not arr:
        return []

    a = arr.copy()
    lo = min(a) if min(a) < 0 else 0   # shift only when there are negatives
    max_val = max(a) - lo              # largest shifted value decides the passes
    exp = 1
    passes = 0

    while max_val // exp > 0:
        a = _count_by_digit(a, exp, lo)
        passes += 1
        print(f"pass {passes}: {a}")
        exp *= 10

    print(f"passes = {passes} (digits of max shifted value = {max_val})")
    return a
