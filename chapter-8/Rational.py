# Chapter 8.6 - the Rational class
class Rational:
    def __init__(self, numerator=0, denominator=1):
        if denominator == 0:
            raise ValueError("denominator cannot be zero")
        divisor = gcd(numerator, denominator)
        sign = 1 if denominator > 0 else -1
        self.__numerator = sign * (numerator // divisor)
        self.__denominator = abs(denominator) // divisor

    def __add__(self, other):
        n = self[0] * other[1] + self[1] * other[0]
        d = self[1] * other[1]
        return Rational(n, d)

    def __sub__(self, other):
        n = self[0] * other[1] - self[1] * other[0]
        d = self[1] * other[1]
        return Rational(n, d)

    def __mul__(self, other):
        return Rational(self[0] * other[0], self[1] * other[1])

    def __truediv__(self, other):
        return Rational(self[0] * other[1], self[1] * other[0])

    def __float__(self):
        return self[0] / self[1]

    def __int__(self):
        return int(float(self))

    def __str__(self):
        if self[1] == 1:
            return str(self[0])
        return str(self[0]) + "/" + str(self[1])

    def __cmp__(self, other):
        temp = self - other
        if temp[0] > 0:
            return 1
        if temp[0] < 0:
            return -1
        return 0

    def __lt__(self, other):
        return self.__cmp__(other) < 0

    def __le__(self, other):
        return self.__cmp__(other) <= 0

    def __gt__(self, other):
        return self.__cmp__(other) > 0

    def __ge__(self, other):
        return self.__cmp__(other) >= 0

    def __eq__(self, other):
        return self.__cmp__(other) == 0

    def __ne__(self, other):
        return self.__cmp__(other) != 0

    def __getitem__(self, index):
        if index == 0:
            return self.__numerator
        return self.__denominator

def gcd(n, d):
    n1, n2 = abs(n), abs(d)
    g = 1
    k = 1
    while k <= n1 and k <= n2:
        if n1 % k == 0 and n2 % k == 0:
            g = k
        k += 1
    return g
