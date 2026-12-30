def quick_sort(lst):
    if len(lst) <= 1:
        return lst
    pivot = lst[0]
    small = [x for x in lst[1:] if x <= pivot]
    large = [x for x in lst[1:] if x > pivot]
    return quick_sort(small) + [pivot] + quick_sort(large)

def partition(lst, low, high):
    pivot = lst[low]
    l, h = low + 1, high
    while h > l:
        while l <= h and lst[l] <= pivot:
            l += 1
        while l <= h and lst[h] > pivot:
            h -= 1
        if h > l:
            lst[l], lst[h] = lst[h], lst[l]
    while h > low and lst[h] >= pivot:
        h -= 1
    if pivot > lst[h]:
        lst[low], lst[h] = lst[h], pivot
        return h
    return low

def quick_sort_inplace(lst, low, high):
    if high > low:
        p = partition(lst, low, high)
        quick_sort_inplace(lst, low, p - 1)
        quick_sort_inplace(lst, p + 1, high)

if __name__ == "__main__":
    print(quick_sort([5, 3, 8, 1, 9, 2]))
    lst = [5, 3, 8, 1, 9, 2]
    quick_sort_inplace(lst, 0, len(lst) - 1)
    print(lst)
