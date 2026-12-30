# Chapter 15.6 - size of a directory by recursion
import os
import sys


def get_size(path):
    if os.path.isfile(path):  # base case: a file
        return os.path.getsize(path)
    total = 0
    for name in os.listdir(path):
        total += get_size(os.path.join(path, name))
    return total


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "."
    try:
        print(get_size(path), "bytes")
    except OSError:
        print("Directory or file does not exist")


if __name__ == "__main__":
    main()
