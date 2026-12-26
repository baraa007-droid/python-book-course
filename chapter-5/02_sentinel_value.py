# Sentinel value: stop at 0, average the rest
data = [80, 90, 100, 0]
index = 0
total = 0
count = 0
number = data[index]
while number != 0:
    total = total + number
    count = count + 1
    index = index + 1
    number = data[index]
print("average:", total / count)
