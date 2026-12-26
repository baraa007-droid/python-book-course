import random
random.seed(3)
x = 0
y = 0
for step in range(10):
    d = random.randint(0, 3)
    if d == 0:
        x = x + 1
    elif d == 1:
        x = x - 1
    elif d == 2:
        y = y + 1
    else:
        y = y - 1
print("final position:", x, y)
