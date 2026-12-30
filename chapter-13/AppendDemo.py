# Chapter 13.2 - appending to the end of a file
def main():
    outfile = open("Info.txt", "w")
    outfile.write("Programming is fun")
    outfile.close()

    outfile = open("Info.txt", "a")
    outfile.write("\nPython is interpreted\n")
    outfile.close()

    infile = open("Info.txt", "r")
    print(infile.read(), end="")
    infile.close()

main()
