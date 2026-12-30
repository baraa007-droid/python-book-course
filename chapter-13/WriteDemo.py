# Chapter 13.2 - writing text to a file
def main():
    outfile = open("Names.txt", "w")
    outfile.write("Sara Ahmed\n")
    outfile.write("Omar Khaled\n")
    outfile.write("Lina Nasser")
    outfile.close()
    print("Names.txt written")

main()
