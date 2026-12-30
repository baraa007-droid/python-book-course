from tkinter import *


class ControlAnimation:
    def __init__(self):
        window = Tk()
        window.title("Control Animation Demo")
        self.width = 250
        self.canvas = Canvas(window, bg="white", width=self.width, height=50)
        self.canvas.pack()

        frame = Frame(window)
        frame.pack()
        Button(frame, text="Stop", command=self.stop).pack(side=LEFT)
        Button(frame, text="Resume", command=self.resume).pack(side=LEFT)
        Button(frame, text="Faster", command=self.faster).pack(side=LEFT)
        Button(frame, text="Slower", command=self.slower).pack(side=LEFT)

        self.x = 0
        self.sleep_time = 100
        self.canvas.create_text(self.x, 30, text="Message moving?",
                                tags="text")
        self.dx = 3
        self.is_stopped = False
        self.animate()
        window.mainloop()

    def stop(self):
        self.is_stopped = True

    def resume(self):
        self.is_stopped = False
        self.animate()

    def faster(self):
        if self.sleep_time > 5:
            self.sleep_time -= 20

    def slower(self):
        self.sleep_time += 20

    def animate(self):
        while not self.is_stopped:
            self.canvas.move("text", self.dx, 0)
            self.canvas.after(self.sleep_time)
            self.canvas.update()
            if self.x < self.width:
                self.x += self.dx
            else:
                self.x = 0
                self.canvas.delete("text")
                self.canvas.create_text(self.x, 30, text="Message moving?",
                                        tags="text")


if __name__ == "__main__":
    ControlAnimation()
