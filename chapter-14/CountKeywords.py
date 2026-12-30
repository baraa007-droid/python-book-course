# Chapter 14 - Counting keywords (14.5)
# Usage: python3 CountKeywords.py [filename]
# Without a filename it counts keywords in a small demo text.
import os.path
import sys

KEY_WORDS = {"and", "as", "assert", "break", "class", "continue", "def",
             "del", "elif", "else", "except", "False", "finally", "for",
             "from", "global", "if", "import", "in", "is", "lambda", "None",
             "nonlocal", "not", "or", "pass", "raise", "return", "True",
             "try", "while", "with", "yield"}


def count_keywords(text):
    return sum(1 for word in text.split() if word in KEY_WORDS)


def main():
    if len(sys.argv) < 2:
        demo = "def f ( x ) : if x in y : return x"
        print("demo keywords:", count_keywords(demo))
        return
    filename = sys.argv[1]
    if not os.path.isfile(filename):
        print("File", filename, "does not exist")
        return
    with open(filename, "r") as infile:
        text = infile.read()
    print("The number of keywords in", filename, "is", count_keywords(text))


if __name__ == "__main__":
    main()
