# Chapter 12: Inheritance and Polymorphism | الوراثة وتعدد الأشكال

Code examples from the Chapter 12 lecture of the Python book course
(Introduction to Programming Using Python by Daniel Liang).

- `GeometricObject.py` - the superclass: color, filled, __str__ (12.2)
- `CircleFromGeometricObject.py` / `RectangleFromGeometricObject.py` - subclasses overriding __str__ (12.2-12.3)
- `TestCircleRectangle.py` - inherited and specialized methods together (12.2)
- `PolymorphismDemo.py` - subclass objects where superclass expected (12.5)
- `DynamicBindingDemo.py` - method chosen at runtime (12.5)
- `IsinstanceDemo.py` - isinstance checks before specialized calls (12.6)
- `StillClock.py` / `DisplayClock.py` - reusable clock widget extending Canvas (12.7, GUI)
- `Course.py` / `TestCourse.py` - designing the Course class (12.9)
- `Stack.py` / `TestStack.py` - stack by composition (12.10)
- `FigureCanvas.py` / `DisplayFigures.py` - figure canvas extending Canvas (12.11, GUI)
- `Triangle.py` - mini project: Triangle extends GeometricObject

Run any non-GUI file with `python3 TestCircleRectangle.py` etc.
GUI files need a display: `python3 DisplayClock.py`.
