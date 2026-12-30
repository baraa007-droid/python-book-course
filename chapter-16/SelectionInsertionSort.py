"""Chapter 16.4.2-16.4.3: selection and insertion sort, O(n^2) worst."""


def selection_sort(lst):
    lst = lst[:]
    steps = 0
    for i in range(len(lst) - 1):
        m = i
        for j in range(i + 1, len(lst)):
            steps += 1
            if lst[j] < lst[m]:
                m = j
        lst[i], lst[m] = lst[m], lst[i]
    return lst, steps


def insertion_sort(lst):
    lst = lst[:]
    for i in range(1, len(lst)):
        key, j = lst[i], i - 1
        while j >= 0 and lst[j] > key:
            lst[j + 1] = lst[j]
            j -= 1
        lst[j + 1] = key
    return lst


if __name__ == "__main__":
    print(selection_sort([5, 2, 9, 1, 7, 3]))
    print(insertion_sort([5, 2, 9, 1, 7, 3]))
