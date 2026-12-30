from tkinter import *


class ChangeLabelDemo:
    def __init__(self):
        window = Tk()
        window.title("Change Label Demo")

        frame1 = Frame(window)
        frame1.pack()
        self.lbl = Label(frame1, text="Programming is fun")
        self.lbl.pack()

        frame2 = Frame(window)
        frame2.pack()
        Label(frame2, text="Enter text: ").grid(row=1, column=1)
        self.msg = StringVar()
        Entry(frame2, textvariable=self.msg).grid(row=1, column=2)
        Button(frame2, text="Change Text",
               command=self.process_button).grid(row=1, column=3)
        self.v1 = StringVar()
        Radiobutton(frame2, text="Red", bg="red", variable=self.v1,
                    value="R", command=self.process_radiobutton).grid(
                        row=1, column=4)
        Radiobutton(frame2, text="Yellow", bg="yellow", variable=self.v1,
                    value="Y", command=self.process_radiobutton).grid(
                        row=1, column=5)

        window.mainloop()

    def process_radiobutton(self):
        if self.v1.get() == "R":
            self.lbl["fg"] = "red"
        elif self.v1.get() == "Y":
            self.lbl["fg"] = "yellow"

    def process_button(self):
        self.lbl["text"] = self.msg.get()


if __name__ == "__main__":
    ChangeLabelDemo()
