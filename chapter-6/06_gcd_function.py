# Chapter 6 - modularizing code: gcd module example (6.7)
# Save the gcd function in GCDFunction.py and import it in other programs:
#   from GCDFunction import gcd
def gcd(n1, n2):
    g = 1
    k = 2
    while k <= n1 and k <= n2:
        if n1 % k == 0 and n2 % k == 0:
            g = k
        k += 1
    return g

print("The greatest common divisor for 45 and 75 is", gcd(45, 75))
