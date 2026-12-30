from tkinter import *


class ScrollText:
    def __init__(self):
        window = Tk()
        window.title("Scroll Text Demo")
        frame1 = Frame(window)
        frame1.pack()
        scrollbar = Scrollbar(frame1)
        scrollbar.pack(side=RIGHT, fill=Y)
        text = Text(frame1, width=40, height=10, wrap=WORD,
                    yscrollcommand=scrollbar.set)
        text.pack()
        scrollbar.config(command=text.yview)
        for i in range(1, 31):
            text.insert(END, f"Line {i}: scroll to see more text.\n")
        window.mainloop()


if __name__ == "__main__":
    ScrollText()
