# Chapter 13.7/13.9 - Circle that raises on a negative radius
import math
from InvalidRadiusException import InvalidRadiusException

class Circle:
    def __init__(self, radius):
        self.set_radius(radius)

    def get_radius(self):
        return self.__radius

    def set_radius(self, radius):
        if radius >= 0:
            self.__radius = radius
        else:
            raise InvalidRadiusException(radius)

    def get_area(self):
        return self.__radius * self.__radius * math.pi

if __name__ == "__main__":
    try:
        c1 = Circle(5)
        print("c1 area is", round(c1.get_area(), 2))
        c2 = Circle(-5)
        print("c2 area is", c2.get_area())
    except InvalidRadiusException as ex:
        print("The radius", ex.radius, "is invalid")
