total = 0
for i in range(1, 11):
    if i == 5:
        break
    total = total + i
print("break total:", total)

for i in range(1, 11):
    if i % 2 != 0:
        continue
    print(i, end=" ")
print()
