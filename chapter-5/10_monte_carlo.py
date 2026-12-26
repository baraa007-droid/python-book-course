import random
random.seed(42)
inside = 0
N = 10000
for i in range(N):
    x = random.random() * 2 - 1
    y = random.random() * 2 - 1
    if x * x + y * y <= 1:
        inside = inside + 1
print("pi estimate:", 4 * inside / N)
