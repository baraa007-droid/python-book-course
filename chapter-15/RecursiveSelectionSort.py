# Chapter 15.5.1 - selection sort by recursion with a helper

def sort(lst):
    _helper(lst, 0, len(lst) - 1)


def _helper(lst, low, high):
    if low < high:
        index_of_min = low
        minimum = lst[low]
        for i in range(low + 1, high + 1):
            if lst[i] < minimum:
                minimum = lst[i]
                index_of_min = i
        lst[index_of_min] = lst[low]
        lst[low] = minimum
        _helper(lst, low + 1, high)


def main():
    data = [3, 2, 1, 5, 9, 0]
    sort(data)
    print(data)


if __name__ == "__main__":
    main()
