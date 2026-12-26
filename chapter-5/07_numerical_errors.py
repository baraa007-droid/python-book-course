# Bad: float counter
s = 0.0
i = 0.01
while i <= 1.0:
    s = s + i
    i = i + 0.01
print("float counter:", s)

# Good: integer counter
s = 0.0
for k in range(1, 101):
    s = s + k / 100
print("integer counter:", s)
