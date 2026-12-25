# 4.12 Case study: determining leap years
for year in (2000, 1900, 2024, 2100):
    isLeap = (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)
    print(year, "is leap:", isLeap)
