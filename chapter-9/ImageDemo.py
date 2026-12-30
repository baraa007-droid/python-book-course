from tkinter import *

# Small demo GIF embedded as base64 so the example runs anywhere.
DEMO_GIF = "R0lGODdhUAA8AIUAAP/SWv7RWvLIWOzDWOW+V+O8V+C6Vty3VtSwVdGuVNCtVMyrVL+gUrSYUauRUJqETpB8TI56TId1S3tsSmBWRl1URlRNRUpGREdEREdDQ0ZCQ0VBQ0NAQ0E+QxQ8jDw7Qjg4Qi0vQBwiPhgfPhMbPQ8YPQAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAACwAAAAAUAA8AEAI/wA9CBxIsKDBgwgTKlzIsKHDhxAjSlwIoKLFixgzatwIYKJEjiBDitToUeFIACMwPqgg4eTJkhRdyhwJs+bMjTVz6tzJs6fPnwNvkgTaUKjRjERPpqwoAsQBAAJCBDiK8SfVqxeJFsRKU6vXr2DDih1LNijIsh+5VkXrQa1LsG6NJhVJIgMGDgviWrQ6sq4GCwYKbABAIYFbvjMLXIg7V69MuI7Pso3MFmLIypgza97MubPnz6BDiwYqdLTezZGzok09NCxryV5fX9YqW2Tj2rB5Kq2I4ENqn7sBMLgQAQIABxMO9wxuMQOBDoyXj1xqcUCJp8qly2wAQkF0xLhbkxoOj/QredWuw09+jfo76NKj48ufT7++fYgBAQA7"


class ImageDemo:
    def __init__(self):
        window = Tk()
        window.title("Image Demo")

        # PhotoImage loads GIF data (or file="image/demo.gif" from disk);
        # keep a reference so the image stays alive.
        self.photo = PhotoImage(data=DEMO_GIF)

        frame1 = Frame(window)
        frame1.pack()
        Label(frame1, image=self.photo).pack(side=LEFT)
        canvas = Canvas(frame1, width=200, height=100)
        canvas.create_image(90, 50, image=self.photo)
        canvas.pack(side=LEFT)

        frame2 = Frame(window)
        frame2.pack()
        Button(frame2, image=self.photo).pack(side=LEFT)
        Checkbutton(frame2, image=self.photo).pack(side=LEFT)
        Radiobutton(frame2, image=self.photo).pack(side=LEFT)

        window.mainloop()


if __name__ == "__main__":
    ImageDemo()
