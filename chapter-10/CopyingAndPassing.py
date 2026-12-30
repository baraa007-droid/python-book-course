# 10.6-10.8 - copying lists, passing to functions, returning a list
list1 = [1, 2]
list2 = list1          # same list, second name
list3 = list1[:]       # real copy
list1[0] = 22
print(list1, list2, list3)

def m(number, numbers):
    number = 1001
    numbers[0] = 5555

x, y = 1, [1, 2, 3]
m(x, y)
print("x is", x, "| y[0] is", y[0])

def add(x, lst=None):  # avoid mutable default argument
    if lst is None:
        lst = []
    if x not in lst:
        lst.append(x)
    return lst

print(add(1), add(2), add(3, [11, 12]))

def reverse(lst):
    result = []
    for element in lst:
        result.insert(0, element)
    return result

print(reverse([1, 2, 3, 4, 5, 6]))
