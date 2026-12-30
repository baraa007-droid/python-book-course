# Chapter 11 (11.7): read a Sudoku solution and check it.
from CheckSudokuSolution import is_valid


def read_a_solution():
    print("Enter a Sudoku puzzle solution:")
    grid = []
    for _ in range(9):
        line = input().strip().split()
        grid.append([int(x) for x in line])
    return grid


def main():
    grid = read_a_solution()
    if is_valid(grid):
        print("Valid solution")
    else:
        print("Invalid solution")


main()
