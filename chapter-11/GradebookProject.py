# Chapter 11 mini project: analyze a gradebook matrix.


def main():
    grades = [[80, 90, 70], [60, 75, 85], [95, 88, 92]]

    for row in grades:
        print("Student avg", round(sum(row) / len(row), 1))

    for col in range(len(grades[0])):
        total = sum(grades[r][col] for r in range(len(grades)))
        print("Subject avg", round(total / len(grades), 1))

    print("Highest", max(max(row) for row in grades))


main()
