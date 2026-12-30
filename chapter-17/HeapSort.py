def sift_down(lst, i, size):
    while True:
        left, right = 2 * i + 1, 2 * i + 2
        largest = i
        if left < size and lst[left] > lst[largest]:
            largest = left
        if right < size and lst[right] > lst[largest]:
            largest = right
        if largest == i:
            break
        lst[i], lst[largest] = lst[largest], lst[i]
        i = largest

def build_heap(lst):
    n = len(lst)
    for i in range(n // 2 - 1, -1, -1):
        sift_down(lst, i, n)
    return lst

def heap_sort(lst):
    n = len(lst)
    build_heap(lst)
    for end in range(n - 1, 0, -1):
        lst[0], lst[end] = lst[end], lst[0]
        sift_down(lst, 0, end)
    return lst

if __name__ == "__main__":
    print(heap_sort([5, 3, 8, 1, 9, 2]))
