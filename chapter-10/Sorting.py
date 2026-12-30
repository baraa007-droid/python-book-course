# 10.11 - selection sort and insertion sort
def selectionSort(lst):
    for i in range(len(lst) - 1):
        currentMin, currentMinIndex = lst[i], i
        for j in range(i + 1, len(lst)):
            if currentMin > lst[j]:
                currentMin, currentMinIndex = lst[j], j
        if currentMinIndex != i:
            lst[currentMinIndex] = lst[i]
            lst[i] = currentMin

def insertionSort(lst):
    for i in range(1, len(lst)):
        currentElement = lst[i]
        k = i - 1
        while k >= 0 and lst[k] > currentElement:
            lst[k + 1] = lst[k]
            k -= 1
        lst[k + 1] = currentElement

a = [2, 9, 5, 4, 8, 1, 6]
selectionSort(a)
print(a)
b = [2, 9, 5, 4, 8, 1, 6]
insertionSort(b)
print(b)
