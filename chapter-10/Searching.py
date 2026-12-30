# 10.10 - linear search and binary search
def linearSearch(lst, key):
    for i in range(len(lst)):
        if key == lst[i]:
            return i
    return -1

def binarySearch(lst, key):
    low, high = 0, len(lst) - 1
    while high >= low:
        mid = (low + high) // 2
        if key < lst[mid]:
            high = mid - 1
        elif key == lst[mid]:
            return mid
        else:
            low = mid + 1
    return -low - 1  # not found; insertion point is -result - 1

lst = [1, 4, 4, 2, 5, -3, 6, 2]
print(linearSearch(lst, 4), linearSearch(lst, -4))
sorted_lst = [2, 4, 7, 10, 11, 45, 50, 59, 60, 66, 69, 70, 79]
print(binarySearch(sorted_lst, 11), binarySearch(sorted_lst, 12))
