# Chapter 12.10 - test the Stack class
from Stack import Stack


def main():
    stack = Stack()
    for i in range(10):
        stack.push(i)
    while not stack.isEmpty():
        print(stack.pop(), end=" ")
    print()


main()
