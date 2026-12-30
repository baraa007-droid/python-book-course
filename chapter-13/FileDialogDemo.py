# Chapter 13.3 - file dialogs (needs a graphical display to run)
from tkinter.filedialog import askopenfilename, asksaveasfilename

def main():
    filename_for_reading = askopenfilename()
    print("You can read from", filename_for_reading)
    filename_for_writing = asksaveasfilename()
    print("You can write data to", filename_for_writing)

if __name__ == "__main__":
    main()
