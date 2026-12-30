# Chapter 13.2 - writing and reading numeric data
from random import randint, seed

def main():
    seed(7)
    outfile = open("Numbers.txt", "w")
    for i in range(10):
        outfile.write(str(randint(0, 9)) + " ")
    outfile.close()

    infile = open("Numbers.txt", "r")
    s = infile.read()
    numbers = [int(x) for x in s.split()]
    infile.close()
    for number in numbers:
        print(number, end=" ")
    print()
    print("sum =", sum(numbers))

main()
