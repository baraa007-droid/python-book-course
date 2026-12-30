from tkinter import *


class MouseKeyEventDemo:
    def __init__(self):
        window = Tk()
        window.title("Event Demo")
        canvas = Canvas(window, bg="white", width=200, height=100)
        canvas.pack()
        canvas.bind("<Button-1>", self.process_mouse_event)
        canvas.bind("<Key>", self.process_key_event)
        canvas.focus_set()
        window.mainloop()

    def process_mouse_event(self, event):
        print("clicked at", event.x, event.y)
        print("Position in the screen", event.x_root, event.y_root)
        print("Which button is clicked?", event.num)

    def process_key_event(self, event):
        print("keysym?", event.keysym)
        print("char?", event.char)
        print("keycode?", event.keycode)


if __name__ == "__main__":
    MouseKeyEventDemo()
