from tkinter import *


class CanvasDemo:
    def __init__(self):
        window = Tk()
        window.title("Canvas Demo")
        self.canvas = Canvas(window, width=200, height=100, bg="white")
        self.canvas.pack()

        frame = Frame(window)
        frame.pack()
        buttons = [("Rectangle", self.display_rect),
                   ("Oval", self.display_oval),
                   ("Arc", self.display_arc),
                   ("Polygon", self.display_polygon),
                   ("Line", self.display_line),
                   ("String", self.display_string),
                   ("Clear", self.clear_canvas)]
        for i, (text, command) in enumerate(buttons, start=1):
            Button(frame, text=text, command=command).grid(row=1, column=i)

        window.mainloop()

    def display_rect(self):
        self.canvas.create_rectangle(10, 10, 190, 90, tags="rect")

    def display_oval(self):
        self.canvas.create_oval(10, 10, 190, 90, fill="red", tags="oval")

    def display_arc(self):
        self.canvas.create_arc(10, 10, 190, 90, start=0, extent=90,
                               width=8, fill="red", tags="arc")

    def display_polygon(self):
        self.canvas.create_polygon(10, 10, 190, 90, 30, 50, tags="polygon")

    def display_line(self):
        self.canvas.create_line(10, 10, 190, 90, fill="red", tags="line")
        self.canvas.create_line(10, 90, 190, 10, width=9, arrow="last",
                                activefill="blue", tags="line")

    def display_string(self):
        self.canvas.create_text(60, 40, text="Hi, I am a string",
                                font="Times 10 bold underline", tags="string")

    def clear_canvas(self):
        self.canvas.delete("rect", "oval", "arc", "polygon", "line", "string")


if __name__ == "__main__":
    CanvasDemo()
