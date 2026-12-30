# Chapter 13.2 - copy a file line by line, counting lines and chars
import os.path
import sys

def copy_file(source, target):
    if os.path.isfile(target):
        print(target + " already exists")
        return
    infile = open(source, "r")
    outfile = open(target, "w")
    count_lines = count_chars = 0
    for line in infile:
        count_lines += 1
        count_chars += len(line)
        outfile.write(line)
    infile.close()
    outfile.close()
    print(count_lines, "lines and", count_chars, "chars copied")

if __name__ == "__main__":
    copy_file("Names.txt", "NamesCopy.txt")
