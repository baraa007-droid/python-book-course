"""Maximum height of an AVL tree (20.9).

Minimum number of nodes in an AVL tree of height h:
    N(0) = 1, N(1) = 2, N(h) = N(h-1) + N(h-2) + 1
This grows like the Fibonacci numbers, so h is O(log n),
at most about 1.44 * log2(n + 2).
"""
import math


def min_nodes(h):
    if h == 0:
        return 1
    if h == 1:
        return 2
    a, b = 1, 2
    for _ in range(2, h + 1):
        a, b = b, b + a + 1
    return b


for h in range(0, 11):
    print("height", h, "min nodes", min_nodes(h))

for n in [15, 100, 1000, 1000000]:
    print("n", n, "max height about", round(1.44 * math.log2(n + 2), 1))
