# Chapter 11 (11.2): processing two-dimensional lists.
import random


def main():
    matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

    # Print as a table
    for row in matrix:
        for value in row:
            print(value, end=" ")
        print()

    # Sum all elements
    total = 0
    for row in matrix:
        for value in row:
            total += value
    print("Total is", total)

    # Sum by column
    for column in range(len(matrix[0])):
        total = 0
        for row in range(len(matrix)):
            total += matrix[row][column]
        print("Sum for column", column, "is", total)

    # Row with the largest sum
    max_row = sum(matrix[0])
    index_of_max_row = 0
    for row in range(1, len(matrix)):
        if sum(matrix[row]) > max_row:
            max_row = sum(matrix[row])
            index_of_max_row = row
    print("Row", index_of_max_row, "has the maximum sum of", max_row)

    # Safe zero matrix: each row is an independent list
    zeros = [[0] * 4 for _ in range(3)]
    zeros[0][0] = 9
    print(zeros)

    # Random matrix (seeded so the output is reproducible)
    random.seed(7)
    random_matrix = []
    for row in range(3):
        random_matrix.append([])
        for _ in range(4):
            random_matrix[row].append(random.randint(0, 99))
    print(random_matrix)

    # Sorting rows compares element by element
    points = [[4, 2], [1, 7], [4, 5], [1, 2], [1, 1], [4, 1]]
    points.sort()
    print(points)


main()
