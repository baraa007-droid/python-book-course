# Chapter 14 - Occurrences of words (14.7)
# Usage: python3 CountOccurrenceOfWords.py [filename]
# Without a filename it analyses a small demo text.
import sys


def replace_punctuations(line):
    for ch in line:
        if ch in "~@#$%^&*()_-+=<>?/,.;:!{}[]|'\"":
            line = line.replace(ch, " ")
    return line


def count_words(text):
    counts = {}
    for line in text.splitlines():
        words = replace_punctuations(line.lower()).split()
        for word in words:
            if word in counts:
                counts[word] += 1
            else:
                counts[word] = 1
    return counts


def top_words(text, limit=10):
    counts = count_words(text)
    pairs = list(counts.items())
    items = [[x, y] for (y, x) in pairs]   # reverse: count first
    items.sort()
    result = []
    for i in range(len(items) - 1, max(-1, len(items) - 1 - limit), -1):
        result.append((items[i][1], items[i][0]))
    return result


def main():
    if len(sys.argv) < 2:
        text = "the cat, the dog! The cat sleeps."
    else:
        with open(sys.argv[1], "r") as infile:
            text = infile.read()
    for word, count in top_words(text):
        print(word + "\t" + str(count))


if __name__ == "__main__":
    main()
