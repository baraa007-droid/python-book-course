"""Chapter 16.8: closest pair of points, brute force O(n^2).

The lecture analyzes the divide-and-conquer improvement to O(n log n)
using a narrow strip around the dividing line.
"""
import math


def closest_pair(pts):
    best = None
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            d = math.dist(pts[i], pts[j])
            if best is None or d < best[0]:
                best = (d, pts[i], pts[j])
    return best


if __name__ == "__main__":
    pts = [(1, 2), (4, 6), (7, 3), (9, 9), (3, 4)]
    d, a, b = closest_pair(pts)
    print(round(d, 3), a, b)  # 2.236 (4, 6) (3, 4)
