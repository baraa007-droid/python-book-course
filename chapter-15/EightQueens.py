# Chapter 15.9 - Eight Queens by recursive search with backtracking
SIZE = 8


def is_valid(queens, row, column):
    for i in range(1, row + 1):
        if queens[row - i] == column:  # same column
            return False
        if queens[row - i] == column - i:  # upper-left diagonal
            return False
        if queens[row - i] == column + i:  # upper-right diagonal
            return False
    return True


def search(queens, row):
    if row == SIZE:  # a solution is found
        return True
    for column in range(SIZE):
        queens[row] = column
        if is_valid(queens, row, column) and search(queens, row + 1):
            return True
    return False


def main():
    queens = SIZE * [-1]
    search(queens, 0)
    print(queens)
    for row in range(SIZE):
        print(" ".join("Q" if queens[row] == col else "." for col in range(SIZE)))


if __name__ == "__main__":
    main()
