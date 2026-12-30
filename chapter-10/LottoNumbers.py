# 10.3 - mark covered numbers with a boolean list
def covered_all(numbers, size=99):
    isCovered = size * [False]
    for number in numbers:
        if number == 0:
            break
        isCovered[number - 1] = True
    return all(isCovered)

print(covered_all([1, 2, 3, 4, 5], size=5))
print(covered_all([2, 5, 6, 5, 4, 3, 0]))
