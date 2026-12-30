from tkinter import *


class EnlargeShrinkCircle:
    def __init__(self):
        self.radius = 50
        window = Tk()
        window.title("Control Circle Demo")
        self.canvas = Canvas(window, bg="white", width=200, height=200)
        self.canvas.pack()
        self.draw_circle()
        self.canvas.bind("<Button-1>", self.increase_circle)
        self.canvas.bind("<Button-3>", self.decrease_circle)
        window.mainloop()

    def draw_circle(self):
        self.canvas.create_oval(100 - self.radius, 100 - self.radius,
                                100 + self.radius, 100 + self.radius,
                                tags="oval")

    def increase_circle(self, event):
        self.canvas.delete("oval")
        if self.radius < 100:
            self.radius += 2
        self.draw_circle()

    def decrease_circle(self, event):
        self.canvas.delete("oval")
        if self.radius > 2:
            self.radius -= 2
        self.draw_circle()


if __name__ == "__main__":
    EnlargeShrinkCircle()
