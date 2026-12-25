# Mini project: smart grade calculator
score = 85
attendance = 90
passed = score >= 60 and attendance >= 75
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
message = "Keep it up!" if passed else "Try again"
print("Passed:", passed)
print("Grade:", grade)
print(message)
