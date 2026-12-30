"""Chapter 16.2-16.3: counting steps and Big O examples."""


def linear_search(lst, key):
    steps = 0
    for x in lst:
        steps += 1
        if x == key:
            return steps
    return steps


def nested_count(n):
    k = 0
    for i in range(n):
        for j in range(n):
            k += 1
    return k


def power_fast(a, n):
    result, steps = 1, 0
    while n > 0:
        steps += 1
        if n % 2 == 1:
            result *= a
        a *= a
        n //= 2
    return result, steps


if __name__ == "__main__":
    print(linear_search([5, 2, 9, 1], 9))   # 3 comparisons, O(n)
    print(nested_count(4))                  # 16, O(n^2)
    print(power_fast(2, 10))                # (1024, 4), O(log n)
