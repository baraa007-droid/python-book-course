class Rectangle:
    def __init__(self, width=1, height=2):
        self.__width = width
        self.__height = height

    def getWidth(self):
        return self.__width

    def getHeight(self):
        return self.__height

    def getArea(self):
        return self.__width * self.__height

    def getPerimeter(self):
        return 2 * (self.__width + self.__height)


r1 = Rectangle(4, 40)
r2 = Rectangle(3.5, 35.7)
print(r1.getArea(), r1.getPerimeter())
print(round(r2.getArea(), 2), r2.getPerimeter())
