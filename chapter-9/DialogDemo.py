import tkinter.messagebox
import tkinter.simpledialog


def main():
    tkinter.messagebox.showinfo("showinfo", "This is an info msg")
    tkinter.messagebox.showwarning("showwarning", "This is a warning")
    tkinter.messagebox.showerror("showerror", "This is an error")

    is_yes = tkinter.messagebox.askyesno("askyesno", "Continue?")
    print(is_yes)

    is_ok = tkinter.messagebox.askokcancel("askokcancel", "OK?")
    print(is_ok)

    result = tkinter.messagebox.askyesnocancel(
        "askyesnocancel", "Yes, No, Cancel?")
    print(result)

    name = tkinter.simpledialog.askstring("askstring", "Enter your name")
    print(name)

    age = tkinter.simpledialog.askinteger("askinteger", "Enter your age")
    print(age)

    weight = tkinter.simpledialog.askfloat("askfloat", "Enter your weight")
    print(weight)


if __name__ == "__main__":
    main()
