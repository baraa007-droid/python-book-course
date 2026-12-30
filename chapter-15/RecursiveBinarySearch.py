# Chapter 15.5.2 - binary search by recursion (list must be sorted)

def recursive_binary_search(lst, key):
    return _helper(lst, key, 0, len(lst) - 1)


def _helper(lst, key, low, high):
    if low > high:  # exhausted without a match
        return -low - 1
    mid = (low + high) // 2
    if key < lst[mid]:
        return _helper(lst, key, low, mid - 1)
    if key == lst[mid]:
        return mid
    return _helper(lst, key, mid + 1, high)


def main():
    data = [3, 5, 6, 8, 9, 12, 34, 36]
    print(recursive_binary_search(data, 3))
    print(recursive_binary_search(data, 4))
    print(recursive_binary_search(data, 9))


if __name__ == "__main__":
    main()
