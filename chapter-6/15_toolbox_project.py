# Chapter 6 - small project: calculation toolbox
def area(w, h):
    return w * h

def perimeter(w, h):
    return 2 * (w + h)

def isPrime(n):
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return n > 1

print(area(5, 3), perimeter(5, 3), isPrime(29))
