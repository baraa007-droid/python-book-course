import random, time
from BubbleSort import bubble_sort
from MergeSort import merge_sort
from QuickSort import quick_sort
from HeapSort import heap_sort

if __name__ == "__main__":
    random.seed(1)
    data = [random.randint(0, 100000) for _ in range(2000)]
    for name, fn in [("bubble", bubble_sort), ("merge", merge_sort),
                     ("quick", quick_sort), ("heap", heap_sort)]:
        lst = data[:]
        t0 = time.time()
        result = fn(lst)
        print(name, round(time.time() - t0, 3), "sec", result == sorted(data))
