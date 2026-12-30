# Chapter 12.6 - isinstance checks before specialized calls
from CircleFromGeometricObject import Circle
from RectangleFromGeometricObject import Rectangle


def displayObject(g):
    print("Area is", g.getArea())
    print("Perimeter is", g.getPerimeter())
    if isinstance(g, Circle):
        print("Diameter is", g.getDiameter())
    elif isinstance(g, Rectangle):
        print("Width is", g.getWidth())
        print("Height is", g.getHeight())


def main():
    c = Circle(4)
    r = Rectangle(1, 3)
    print("Circle...")
    displayObject(c)
    print("Rectangle...")
    displayObject(r)


main()
