"""Chapter 16.4.4: Towers of Hanoi needs 2^n - 1 moves, O(2^n)."""


def hanoi_moves(n):
    if n == 1:
        return 1
    return 2 * hanoi_moves(n - 1) + 1


if __name__ == "__main__":
    for n in [3, 10, 20]:
        print(n, hanoi_moves(n))
