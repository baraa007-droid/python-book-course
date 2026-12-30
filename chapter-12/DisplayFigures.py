# Chapter 12.11 - seven figures in a panel (GUI, needs a display)
from tkinter import Tk
from FigureCanvas import FigureCanvas


class DisplayFigures:
    def __init__(self):
        window = Tk()
        window.title("Display Figures")

        figures = [
            FigureCanvas(window, "line", width=100, height=100),
            FigureCanvas(window, "rectangle", False, 100, 100),
            FigureCanvas(window, "oval", False, 100, 100),
            FigureCanvas(window, "arc", False, 100, 100),
            FigureCanvas(window, "rectangle", True, 100, 100),
            FigureCanvas(window, "oval", True, 100, 100),
            FigureCanvas(window, "arc", True, 100, 100),
        ]
        for i, figure in enumerate(figures):
            figure.grid(row=1, column=i + 1)

        window.mainloop()


if __name__ == "__main__":
    DisplayFigures()
