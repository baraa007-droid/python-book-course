# Chapter 8.6 - testing the Rational class
from Rational import Rational

r1 = Rational(4, 2)
r2 = Rational(2, 3)
print(r1, "+", r2, "=", r1 + r2)
print(r1, "-", r2, "=", r1 - r2)
print(r1, "*", r2, "=", r1 * r2)
print(r1, "/", r2, "=", r1 / r2)
print(r1, ">", r2, "is", r1 > r2)
print(r1, ">=", r2, "is", r1 >= r2)
print(r1, "<", r2, "is", r1 < r2)
print(r1, "<=", r2, "is", r1 <= r2)
print(r1, "==", r2, "is", r1 == r2)
print(r1, "!=", r2, "is", r1 != r2)
print("int(r2) is", int(r2))
print("float(r2) is", float(r2))
print("r2[0] is", r2[0])
print("r2[1] is", r2[1])
