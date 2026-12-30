from tkinter import *


class ClickCounter:
    def __init__(self):
        self.count = 0
        window = Tk()
        window.title("Click Counter")
        self.var = StringVar(value="Clicks: 0")
        Label(window, textvariable=self.var).pack()
        Button(window, text="Click", command=self.increase).pack()
        Button(window, text="Reset", command=self.reset).pack()
        window.mainloop()

    def increase(self):
        self.count += 1
        self.var.set(f"Clicks: {self.count}")

    def reset(self):
        self.count = 0
        self.var.set("Clicks: 0")


if __name__ == "__main__":
    ClickCounter()
