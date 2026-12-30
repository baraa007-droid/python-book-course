from tkinter import *


class PopupMenuDemo:
    def __init__(self):
        window = Tk()
        window.title("Popup Menu Demo")

        self.menu = Menu(window, tearoff=0)
        self.menu.add_command(label="Draw a line", command=self.display_line)
        self.menu.add_command(label="Draw an oval", command=self.display_oval)
        self.menu.add_command(label="Draw a rectangle",
                              command=self.display_rect)
        self.menu.add_command(label="Clear", command=self.clear_canvas)

        self.canvas = Canvas(window, width=200, height=100, bg="white")
        self.canvas.pack()
        self.canvas.bind("<Button-3>", self.popup)

        window.mainloop()

    def display_rect(self):
        self.canvas.create_rectangle(10, 10, 190, 90, tags="rect")

    def display_oval(self):
        self.canvas.create_oval(10, 10, 190, 90, tags="oval")

    def display_line(self):
        self.canvas.create_line(10, 10, 190, 90, tags="line")
        self.canvas.create_line(10, 90, 190, 10, tags="line")

    def clear_canvas(self):
        self.canvas.delete("rect", "oval", "line")

    def popup(self, event):
        self.menu.post(event.x_root, event.y_root)


if __name__ == "__main__":
    PopupMenuDemo()
