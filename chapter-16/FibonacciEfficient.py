"""Chapter 16.5: recursive Fibonacci is exponential; improved is O(n)."""

calls = 0


def fib_recursive(n):
    global calls
    calls += 1
    if n < 2:
        return n
    return fib_recursive(n - 1) + fib_recursive(n - 2)


def fib_improved(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


if __name__ == "__main__":
    print(fib_recursive(10), calls)  # 55, 177 calls
    print(fib_improved(50))          # instant, O(n)
