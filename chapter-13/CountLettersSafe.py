# Chapter 13.6 - keep asking until the filename is correct
from CountEachLetter import count_letters

def main():
    while True:
        try:
            filename = input("Enter a filename: ").strip()
            infile = open(filename, "r")
            break
        except IOError:
            print("File", filename, "does not exist. Try again")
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
