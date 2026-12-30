# Chapter 13.4 - count each letter in a file (case-insensitive)
def count_letters(line, counts):
    for ch in line:
        if ch.isalpha():
            counts[ord(ch) - ord("a")] += 1

def main():
    filename = input("Enter a filename: ").strip()
    infile = open(filename, "r")
    counts = 26 * [0]
    for line in infile:
        count_letters(line.lower(), counts)
    infile.close()
    for i in range(len(counts)):
        if counts[i] != 0:
            print(chr(ord("a") + i), "appears", counts[i],
                  "time" if counts[i] == 1 else "times")

if __name__ == "__main__":
    main()
