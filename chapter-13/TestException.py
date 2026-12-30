# Chapter 13.6 - try / except / else / finally
def divide(number1, number2):
    try:
        result = number1 / number2
        print("Result is", result)
    except ZeroDivisionError:
        print("Division by zero!")
    except TypeError:
        print("Numbers only, please")
    else:
        print("No exceptions")
    finally:
        print("The finally clause is executed")

if __name__ == "__main__":
    divide(3, 4)
    divide(2, 0)
    divide("a", 2)
