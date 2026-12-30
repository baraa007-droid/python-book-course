# 10.1 - store numbers in a list, average, count above average
numbers = [1, 2, 3, 4, 5]
average = sum(numbers) / len(numbers)
count = 0
for n in numbers:
    if n > average:
        count += 1
print("Average is", average)
print("Number of elements above the average is", count)
