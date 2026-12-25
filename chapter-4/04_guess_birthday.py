# 4.5 Case study: guessing birthdays (answers fixed for tracing: yes, yes, no, no, yes)
day = 0
for value, answer in [(1, 1), (2, 1), (4, 0), (8, 0), (16, 1)]:
    if answer == 1:
        day += value
print("Your birthday is", day)
