"""Chapter 16.10: convex hull by sorting and a stack, O(n log n).

Gift wrapping is O(n h) where h is the hull size; Graham-style
sorting wins when most points lie on the hull.
"""


def cross(o, a, b):
    return ((a[0] - o[0]) * (b[1] - o[1])
            - (a[1] - o[1]) * (b[0] - o[0]))


def half(pts):
    out = []
    for p in pts:
        while len(out) >= 2 and cross(out[-2], out[-1], p) <= 0:
            out.pop()
        out.append(p)
    return out


def convex_hull(points):
    pts = sorted(set(points))
    return half(pts)[:-1] + half(pts[::-1])[:-1]


if __name__ == "__main__":
    print(convex_hull([(1, 1), (2, 5), (5, 4), (6, 1), (3, 3), (0, 3)]))
