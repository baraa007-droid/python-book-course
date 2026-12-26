for i in range(5):
    print(i)
print(list(range(1, 6)))
print(list(range(0, 10, 2)))
print(list(range(10, 0, -1)))

total = 0
for i in range(1, 101):
    total = total + i
print("sum 1..100 =", total)
