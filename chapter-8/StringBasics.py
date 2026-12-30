# Chapter 8.2 - string basics
s = "Welcome"
print(len(s), max(s), min(s))
print(s[0], s[-1], s[1:4], s[:6], s[4:], s[1:-1])
print(s + " to Python")
print(s * 2)
print("come" in s, "xyz" not in s)
print("green" > "glow", "ab" <= "abc")
for ch in s:
    print(ch, end=" ")
print()
