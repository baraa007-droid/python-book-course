# Chapter 15.1/15.4 - countdown, repeated printing, print order, power, sum

def countdown(n):
    if n == 0:
        return
    print(n)
    countdown(n - 1)


def n_print(message, n):
    if n >= 1:
        print(message)
        n_print(message, n - 1)


def power2(n):
    if n == 0:
        return 1
    return 2 * power2(n - 1)


def sum_to(n, acc=0):  # tail recursive
    if n == 0:
        return acc
    return sum_to(n - 1, acc + n)


def main():
    countdown(3)
    n_print("Welcome", 2)
    print(power2(5))
    print(sum_to(100))


if __name__ == "__main__":
    main()
