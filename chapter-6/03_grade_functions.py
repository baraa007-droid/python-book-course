# Chapter 6 - void vs value-returning functions (6.4)
def printGrade(score):
    if score < 0 or score > 100:
        print("Invalid score")
        return
    print(getGrade(score))

def getGrade(score):
    if score >= 90:
        return 'A'
    elif score >= 80:
        return 'B'
    elif score >= 70:
        return 'C'
    elif score >= 60:
        return 'D'
    else:
        return 'F'

printGrade(78.5)
print("The grade is", getGrade(95))
