# Chapter 13.8 - access the exception object with "as ex"
def read_number(text):
    try:
        number = int(text)
        print("The number entered is", number)
    except ValueError as ex:
        print("Exception:", ex)

if __name__ == "__main__":
    read_number("34")
    read_number("one")
