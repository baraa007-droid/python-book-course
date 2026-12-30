"""Chapter 16.7: prime checking to sqrt, and the sieve of Eratosthenes."""


def is_prime(i):
    if i < 2:
        return False
    for d in range(2, int(i ** 0.5) + 1):
        if i % d == 0:
            return False
    return True


def sieve(n):
    is_p = [True] * (n + 1)
    is_p[0] = is_p[1] = False
    for i in range(2, int(n ** 0.5) + 1):
        if is_p[i]:
            for j in range(i * i, n + 1, i):
                is_p[j] = False
    return [i for i in range(n + 1) if is_p[i]]


if __name__ == "__main__":
    print(is_prime(1), is_prime(91), is_prime(97))
    print(sieve(30))
    print(len(sieve(100)))  # 25
