# Chapter 15.3 - Fibonacci numbers by recursion, with a call counter

calls = 0


def fib(index):
    global calls
    calls += 1
    if index == 0:  # base case
        return 0
    if index == 1:  # base case
        return 1
    return fib(index - 1) + fib(index - 2)


def fib_loop(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def main():
    global calls
    print("fib(6) =", fib(6), "calls:", calls)
    calls = 0
    print("fib(10) =", fib(10), "calls:", calls)
    print("fib_loop(50) =", fib_loop(50))


if __name__ == "__main__":
    main()
