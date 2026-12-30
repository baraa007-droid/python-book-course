# Chapter 15.8 - Sierpinski triangle logic (counting version, no GUI needed)
# The book draws with tkinter; here we count triangles and show midpoints.

def midpoint(p1, p2):
    return [(p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2]


def count_triangles(order):
    if order == 0:  # base condition: draw one triangle
        return 1
    return 3 * count_triangles(order - 1)


def main():
    print([count_triangles(i) for i in range(5)])
    print(midpoint([0, 0], [10, 20]))


if __name__ == "__main__":
    main()
