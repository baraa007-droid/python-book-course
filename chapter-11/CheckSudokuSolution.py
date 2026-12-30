# Chapter 11 (11.7): check whether a Sudoku solution is valid.


def is_valid(grid):
    for i in range(9):
        for j in range(9):
            if grid[i][j] < 1 or grid[i][j] > 9 \
                    or not is_valid_at(i, j, grid):
                return False
    return True


def is_valid_at(i, j, grid):
    # Check the row
    for column in range(9):
        if column != j and grid[i][column] == grid[i][j]:
            return False

    # Check the column
    for row in range(9):
        if row != i and grid[row][j] == grid[i][j]:
            return False

    # Check the 3-by-3 box
    for row in range((i // 3) * 3, (i // 3) * 3 + 3):
        for col in range((j // 3) * 3, (j // 3) * 3 + 3):
            if row != i and col != j and grid[row][col] == grid[i][j]:
                return False

    return True


# Camel-case aliases matching the names used in the lecture slides.
isValid = is_valid
isValidAt = is_valid_at
