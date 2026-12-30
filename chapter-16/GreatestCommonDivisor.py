"""Chapter 16.6: brute force vs Euclid's algorithm O(log n)."""


def gcd_brute(m, n):
    d = min(m, n)
    steps = 0
    while d >= 1:
        steps += 1
        if m % d == 0 and n % d == 0:
            return d, steps
        d -= 1


def gcd_euclid(m, n):
    steps = 0
    while n != 0:
        steps += 1
        m, n = n, m % n
    return m, steps


if __name__ == "__main__":
    print(gcd_brute(48, 36))    # (12, 25)
    print(gcd_euclid(48, 36))   # (12, 2)
    print(gcd_euclid(1071, 462))  # (21, 3)
