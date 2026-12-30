from tkinter import *


class MenuDemo:
    def __init__(self):
        window = Tk()
        window.title("Menu Demo")

        menubar = Menu(window)
        window.config(menu=menubar)

        operation_menu = Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Operation", menu=operation_menu)
        operation_menu.add_command(label="Add", command=self.add)
        operation_menu.add_command(label="Subtract", command=self.subtract)
        operation_menu.add_command(label="Multiply", command=self.multiply)
        operation_menu.add_command(label="Divide", command=self.divide)

        exit_menu = Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Exit", menu=exit_menu)
        exit_menu.add_command(label="Quit", command=window.quit)

        frame1 = Frame(window)
        frame1.grid(row=1, column=1, pady=10)
        Label(frame1, text="Number 1:").pack(side=LEFT)
        self.v1 = StringVar()
        Entry(frame1, width=5, textvariable=self.v1,
              justify=RIGHT).pack(side=LEFT)
        Label(frame1, text="Number 2:").pack(side=LEFT)
        self.v2 = StringVar()
        Entry(frame1, width=5, textvariable=self.v2,
              justify=RIGHT).pack(side=LEFT)
        Label(frame1, text="Result:").pack(side=LEFT)
        self.v3 = StringVar()
        Entry(frame1, width=5, textvariable=self.v3,
              justify=RIGHT).pack(side=LEFT)

        frame2 = Frame(window)
        frame2.grid(row=2, column=1, pady=10, sticky=E)
        Button(frame2, text="Add", command=self.add).pack(side=LEFT)
        Button(frame2, text="Subtract",
               command=self.subtract).pack(side=LEFT)
        Button(frame2, text="Multiply",
               command=self.multiply).pack(side=LEFT)
        Button(frame2, text="Divide", command=self.divide).pack(side=LEFT)

        window.mainloop()

    def add(self):
        self.v3.set(float(self.v1.get()) + float(self.v2.get()))

    def subtract(self):
        self.v3.set(float(self.v1.get()) - float(self.v2.get()))

    def multiply(self):
        self.v3.set(float(self.v1.get()) * float(self.v2.get()))

    def divide(self):
        self.v3.set(float(self.v1.get()) / float(self.v2.get()))


if __name__ == "__main__":
    MenuDemo()
