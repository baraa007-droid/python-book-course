# Chapter 6 - sum function (6.1)
def sum(i1, i2):
    result = 0
    for i in range(i1, i2 + 1):
        result += i
    return result

print(sum(1, 10))
print(sum(20, 37))
print(sum(35, 49))
