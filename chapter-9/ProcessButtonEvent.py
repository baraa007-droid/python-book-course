from tkinter import *


class ProcessButtonEvent:
    def __init__(self):
        window = Tk()
        window.title("Button Events")
        bt_ok = Button(window, text="OK", fg="red", command=self.process_ok)
        bt_cancel = Button(window, text="Cancel", bg="yellow",
                           command=self.process_cancel)
        bt_ok.pack()
        bt_cancel.pack()
        window.mainloop()

    def process_ok(self):
        print("OK button is clicked")

    def process_cancel(self):
        print("Cancel button is clicked")


if __name__ == "__main__":
    ProcessButtonEvent()
