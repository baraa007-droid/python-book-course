# Chapter 6 - passing arguments by value (6.6)
def increment(n):
    n += 1
    print("n inside the function is", n)

def main():
    x = 1
    print("Before the call, x is", x)
    increment(x)
    print("After the call, x is", x)

main()
