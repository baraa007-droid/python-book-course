# 4.14 Conditional expressions
a, b = 8, 5
maxValue = a if a > b else b
print("max =", maxValue)
number = 7
label = "even" if number % 2 == 0 else "odd"
print(number, "is", label)

# 4.15 Operator precedence
print(2 + 3 * 4)
print((2 + 3) * 4)
print(True or False and False)
