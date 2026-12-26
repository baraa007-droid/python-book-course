tuition = 10000.0
for year in range(10):
    tuition = tuition * 1.05
print("tuition in 10 years:", round(tuition, 2))

total = 0.0
for year in range(4):
    total = total + tuition
    tuition = tuition * 1.05
print("4-year total:", round(total, 2))
