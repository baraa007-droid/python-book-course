n1, n2 = 36, 24
d = min(n1, n2)
while n1 % d != 0 or n2 % d != 0:
    d = d - 1
print("GCD:", d)
