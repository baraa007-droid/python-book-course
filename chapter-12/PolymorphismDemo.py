# Chapter 12.5 - polymorphism: subclass objects where superclass expected
from CircleFromGeometricObject import Circle
from RectangleFromGeometricObject import Rectangle


def displayObject(g):
    print(g.__str__())


def isSameArea(g1, g2):
    return g1.getArea() == g2.getArea()


def main():
    c = Circle(4)
    r = Rectangle(1, 3)
    displayObject(c)
    displayObject(r)
    print("Are the circle and rectangle the same size?",
          isSameArea(c, r))


main()
