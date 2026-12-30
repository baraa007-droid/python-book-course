# Chapter 13.10 - read objects until EOFError
import pickle

def main():
    outfile = open("numbers.dat", "wb")
    for data in [4, 5, 7, 9]:
        pickle.dump(data, outfile)
    outfile.close()

    infile = open("numbers.dat", "rb")
    end_of_file = False
    while not end_of_file:
        try:
            print(pickle.load(infile), end=" ")
        except EOFError:
            end_of_file = True
    infile.close()
    print("\nAll objects are read")

main()
