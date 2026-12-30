# Chapter 11 (11.8): GUI for checking a Sudoku solution.
from tkinter import *  # noqa: F403,F405
import tkinter.messagebox

from CheckSudokuSolution import is_valid


class SudokuGUI:
    def __init__(self):
        window = Tk()  # noqa: F405
        window.title("Check Sudoku Solution")

        frame = Frame(window)  # noqa: F405
        frame.pack()

        self.cells = []
        for i in range(9):
            self.cells.append([])
            for _ in range(9):
                self.cells[i].append(StringVar())  # noqa: F405

        for i in range(9):
            for j in range(9):
                Entry(frame, width=2, justify=RIGHT,  # noqa: F405
                      textvariable=self.cells[i][j]).grid(row=i, column=j)

        Button(window, text="Validate",  # noqa: F405
               command=self.validate).pack()
        window.mainloop()

    def validate(self):
        try:
            values = [[int(x.get()) for x in self.cells[i]]
                      for i in range(9)]
        except ValueError:
            tkinter.messagebox.showwarning(
                "Check Sudoku Solution",
                "Please fill every cell with a number")
            return
        if is_valid(values):
            tkinter.messagebox.showinfo(
                "Check Sudoku Solution", "The solution is valid")
        else:
            tkinter.messagebox.showwarning(
                "Check Sudoku Solution", "The solution is invalid")


if __name__ == "__main__":
    SudokuGUI()
