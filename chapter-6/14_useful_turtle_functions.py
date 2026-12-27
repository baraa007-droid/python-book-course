# Chapter 6 - reusable graphics functions (6.14)
# Run on your computer to see the drawing window.
import turtle

def drawLine(x1, y1, x2, y2):
    turtle.penup()
    turtle.goto(x1, y1)
    turtle.pendown()
    turtle.goto(x2, y2)

def writeText(s, x, y):
    turtle.penup()
    turtle.goto(x, y)
    turtle.pendown()
    turtle.write(s)

def drawPoint(x, y):
    turtle.penup()
    turtle.goto(x, y)
    turtle.pendown()
    turtle.begin_fill()
    turtle.circle(3)
    turtle.end_fill()

def drawCircle(x=0, y=0, radius=10):
    turtle.penup()
    turtle.goto(x, y - radius)
    turtle.pendown()
    turtle.circle(radius)

def drawRectangle(x=0, y=0, width=10, height=10):
    turtle.penup()
    turtle.goto(x - width / 2, y - height / 2)
    turtle.pendown()
    for side in (width, height, width, height):
        turtle.forward(side)
        turtle.right(90)

if __name__ == "__main__":
    drawLine(-50, -50, 50, 50)
    writeText("Testing useful Turtle functions", -50, -60)
    drawPoint(0, 0)
    drawCircle(0, 0, 80)
    drawRectangle(0, 0, 60, 40)
    turtle.hideturtle()
    turtle.done()
