# Chapter 13.11 - address book stored with binary IO (logic core)
import os.path
import pickle

class Address:
    def __init__(self, name, street, city, state, zip_code):
        self.name = name
        self.street = street
        self.city = city
        self.state = state
        self.zip = zip_code

def save_addresses(address_list, filename="address.dat"):
    outfile = open(filename, "wb")
    pickle.dump(address_list, outfile)
    outfile.close()

def load_addresses(filename="address.dat"):
    if not os.path.isfile(filename):
        return []
    try:
        infile = open(filename, "rb")
        address_list = pickle.load(infile)
        infile.close()
    except EOFError:
        address_list = []
    return address_list

if __name__ == "__main__":
    book = [Address("Sara Ahmed", "Main St", "Amman", "AM", "11181"),
            Address("Omar Khaled", "Oak Ave", "Irbid", "IR", "21110")]
    save_addresses(book)
    loaded = load_addresses()
    for a in loaded:
        print(a.name, "-", a.city)
    print(len(loaded), "addresses loaded")
