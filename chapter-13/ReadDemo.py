# Chapter 13.2 - read(), read(n), readline(), readlines()
def main():
    infile = open("Names.txt", "r")
    print(infile.read())
    infile.close()

    infile = open("Names.txt", "r")
    print(repr(infile.read(4)))
    print(repr(infile.read(7)))
    infile.close()

    infile = open("Names.txt", "r")
    print(repr(infile.readline()))
    print(repr(infile.readline()))
    print(repr(infile.readline()))
    print(repr(infile.readline()))
    infile.close()

    infile = open("Names.txt", "r")
    print(infile.readlines())
    infile.close()

main()
