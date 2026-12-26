primes = []
n = 2
while len(primes) < 15:
    ok = True
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            ok = False
            break
    if ok:
        primes.append(n)
    n = n + 1
print(primes)
