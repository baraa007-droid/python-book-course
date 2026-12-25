# 4.16 Detecting the location of an object
import math
centerX, centerY = 0, 0
radius = 10
x, y = 3, 4
distance = math.sqrt((x - centerX) ** 2 + (y - centerY) ** 2)
print("distance =", distance)
if distance < radius:
    print("The point is inside the circle")
elif distance == radius:
    print("The point is on the circle")
else:
    print("The point is outside the circle")
