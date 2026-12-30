"""Chapter 16.4.1: binary search is O(log n) on a sorted list."""


def binary_search(lst, key):
    lo, hi, steps = 0, len(lst) - 1, 0
    while lo <= hi:
        steps += 1
        mid = (lo + hi) // 2
        if lst[mid] == key:
            return mid, steps
        elif key < lst[mid]:
            hi = mid - 1
        else:
            lo = mid + 1
    return -1, steps


if __name__ == "__main__":
    print(binary_search(list(range(10, 110, 10)), 70))  # (6, 4)
    print(binary_search(list(range(1000000)), 999999))  # (999999, 20)
