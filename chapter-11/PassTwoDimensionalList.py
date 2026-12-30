# Chapter 11 (11.3): passing two-dimensional lists to functions.


def get_matrix():
    matrix = []
    number_of_rows = int(input("Enter the number of rows: "))
    number_of_columns = int(input("Enter the number of columns: "))
    for row in range(number_of_rows):
        matrix.append([])
        for _ in range(number_of_columns):
            value = int(input("Enter a value and press Enter: "))
            matrix[row].append(value)
    return matrix


def accumulate(m):
    total = 0
    for row in m:
        total += sum(row)
    return total


def main():
    m = get_matrix()
    print(m)
    print("\nSum of all elements is", accumulate(m))


main()
