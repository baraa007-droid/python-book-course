# Chapter 11 (11.6): GUI for finding the closest pair.
import NearestPoints
from tkinter import *  # noqa: F403,F405

RADIUS = 2


class NearestPointsGUI:
    def __init__(self):
        self.points = []
        window = Tk()  # noqa: F405
        window.title("Find Nearest Points")
        self.canvas = Canvas(window, width=400, height=200)  # noqa: F405
        self.canvas.pack()
        self.canvas.bind("<Button-1>", self.add_point)
        window.mainloop()

    def add_point(self, event):
        if not self.is_too_close_to_other_points(event.x, event.y):
            self.add_this_point(event.x, event.y)

    def add_this_point(self, x, y):
        self.canvas.create_oval(x - RADIUS, y - RADIUS,
                                x + RADIUS, y + RADIUS)
        self.points.append([x, y])
        if len(self.points) > 2:
            p1, p2 = NearestPoints.nearest_points(self.points)
            self.canvas.delete("line")
            self.canvas.create_line(self.points[p1][0], self.points[p1][1],
                                    self.points[p2][0], self.points[p2][1],
                                    tags="line")

    def is_too_close_to_other_points(self, x, y):
        for i in range(len(self.points)):
            if NearestPoints.distance(
                    x, y, self.points[i][0],
                    self.points[i][1]) <= RADIUS + 2:
                return True
        return False


if __name__ == "__main__":
    NearestPointsGUI()
