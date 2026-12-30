# Chapter 15.2 - factorial by recursion (and a tail-recursive version, 15.11)

def factorial(n):
    if n == 0:  # base case
        return 1
    return n * factorial(n - 1)  # recursive call


def factorial_tail(n):
    return _helper(n, 1)


def _helper(n, result):
    if n == 0:
        return result
    return _helper(n - 1, n * result)  # no pending operation: tail recursive


def main():
    print("Factorial of 4 is", factorial(4))
    print("Factorial of 10 is", factorial(10))
    print("Tail factorial of 5 is", factorial_tail(5))


if __name__ == "__main__":
    main()
