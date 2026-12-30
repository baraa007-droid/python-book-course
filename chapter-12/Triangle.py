# Chapter 12 mini project - Triangle extends GeometricObject
from GeometricObject import GeometricObject
import math


class Triangle(GeometricObject):
    def __init__(self, side1=1.0, side2=1.0, side3=1.0):
        super().__init__()
        self.__side1 = side1
        self.__side2 = side2
        self.__side3 = side3

    def getSide1(self):
        return self.__side1

    def getSide2(self):
        return self.__side2

    def getSide3(self):
        return self.__side3

    def getPerimeter(self):
        return self.__side1 + self.__side2 + self.__side3

    def getArea(self):
        s = self.getPerimeter() / 2
        return math.sqrt(s * (s - self.__side1) *
                         (s - self.__side2) * (s - self.__side3))

    def __str__(self):
        return super().__str__() + " sides: " + \
            str(self.__side1) + ", " + str(self.__side2) + \
            ", " + str(self.__side3)


if __name__ == "__main__":
    t = Triangle(3, 4, 5)
    print(t)
    print("Area:", t.getArea(), "Perimeter:", t.getPerimeter())
