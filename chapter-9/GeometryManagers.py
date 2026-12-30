from tkinter import *


class GridManagerDemo:
    def __init__(self, window):
        message = Message(window,
                          text="This Message widget occupies three rows "
                               "and two columns")
        message.grid(row=1, column=1, rowspan=3, columnspan=2)
        Label(window, text="First Name:").grid(row=1, column=3)
        Entry(window).grid(row=1, column=4, padx=5, pady=5)
        Label(window, text="Last Name:").grid(row=2, column=3)
        Entry(window).grid(row=2, column=4)
        Button(window, text="Get Name").grid(row=3, column=4, padx=5,
                                             pady=5, sticky=E)


class PackManagerDemo:
    def __init__(self, window):
        Label(window, text="Blue", bg="blue").pack(side=LEFT)
        Label(window, text="Red", bg="red").pack(side=LEFT, fill=BOTH,
                                                  expand=1)
        Label(window, text="Green", bg="green").pack(side=LEFT, fill=BOTH)


class PlaceManagerDemo:
    def __init__(self, window):
        Label(window, text="Blue", bg="blue").place(x=20, y=20)
        Label(window, text="Red", bg="red").place(x=50, y=50)
        Label(window, text="Green", bg="green").place(x=80, y=80)


if __name__ == "__main__":
    # Change the demo class to try grid / pack / place.
    window = Tk()
    window.title("Geometry Managers Demo")
    GridManagerDemo(window)
    window.mainloop()
