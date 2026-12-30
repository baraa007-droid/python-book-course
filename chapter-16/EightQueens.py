"""Chapter 16.9: Eight Queens by backtracking with early pruning."""


def solve(n=8):
    queens = []

    def ok(row, col):
        return all(col != c and abs(row - r) != abs(col - c)
                   for r, c in enumerate(queens))

    def search(row):
        if row == n:
            return True
        for col in range(n):
            if ok(row, col):
                queens.append(col)
                if search(row + 1):
                    return True
                queens.pop()  # backtrack
        return False

    search(0)
    return queens


if __name__ == "__main__":
    print(solve())  # [0, 4, 7, 5, 2, 6, 1, 3]
