"""Chapter 18: generators and lazy evaluation (18.4)."""


def count_up(n):
    i = 1
    while i <= n:
        yield i
        i += 1


def naturals():
    n = 1
    while True:
        yield n
        n += 1


def squares(limit=3):
    for i in range(1, limit + 1):
        yield i * i


if __name__ == "__main__":
    print(list(count_up(4)))              # [1, 2, 3, 4]
    g = naturals()
    print(next(g), next(g), next(g))      # 1 2 3
    g = squares()
    print(next(g), next(g), list(g))      # 1 4 [9]
    print(sum(v * v for v in count_up(4)))  # generator expression
