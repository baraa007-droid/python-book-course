# Chapter 6 - stepwise refinement: print calendar (6.13)
def printMonth(year, month):
    printMonthTitle(year, month)
    printMonthBody(year, month)

def printMonthTitle(year, month):
    print("        ", getMonthName(month), " ", year)
    print("-----------------------------")
    print(" Sun Mon Tue Wed Thu Fri Sat")

def printMonthBody(year, month):
    startDay = getStartDay(year, month)
    numberOfDaysInMonth = getNumberOfDaysInMonth(year, month)
    for i in range(startDay):
        print("    ", end=" ")
    for i in range(1, numberOfDaysInMonth + 1):
        print(format(i, "4d"), end=" ")
        if (i + startDay) % 7 == 0:
            print()
    print()

def getMonthName(month):
    names = ["January", "February", "March", "April", "May", "June",
             "July", "August", "September", "October", "November", "December"]
    return names[month - 1]

def getStartDay(year, month):
    START_DAY_FOR_JAN_1_1800 = 3
    totalNumberOfDays = getTotalNumberOfDays(year, month)
    return (totalNumberOfDays + START_DAY_FOR_JAN_1_1800) % 7

def getTotalNumberOfDays(year, month):
    total = 0
    for i in range(1800, year):
        total += 366 if isLeapYear(i) else 365
    for i in range(1, month):
        total += getNumberOfDaysInMonth(year, i)
    return total

def getNumberOfDaysInMonth(year, month):
    if month in (1, 3, 5, 7, 8, 10, 12):
        return 31
    if month in (4, 6, 9, 11):
        return 30
    if month == 2:
        return 29 if isLeapYear(year) else 28
    return 0

def isLeapYear(year):
    return year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)

def main():
    year = 2011
    month = 9
    printMonth(year, month)

main()
