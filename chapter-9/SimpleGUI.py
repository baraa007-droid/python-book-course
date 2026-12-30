from tkinter import *


def main():
    window = Tk()
    window.title("Simple GUI")
    label = Label(window, text="Welcome to Python")
    button = Button(window, text="Click Me")
    label.pack()
    button.pack()
    window.mainloop()


if __name__ == "__main__":
    main()
