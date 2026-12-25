# 4.7 Multi-way if-elif-else: grade
score = 85
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"
print("Grade:", grade)

# Nested if
number = 150
if number > 0:
    if number > 100:
        print("positive and large")
    else:
        print("positive and small")
else:
    print("not positive")
