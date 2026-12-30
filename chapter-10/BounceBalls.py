# 10.12 - bouncing balls stored in a list (logic; GUI draws the same state)
class Ball:
    def __init__(self, x=0, y=0, color="red"):
        self.x, self.y = x, y
        self.dx = self.dy = 2
        self.radius = 3
        self.color = color

    def step(self, width, height):
        if self.x > width or self.x < 0:
            self.dx = -self.dx
        if self.y > height or self.y < 0:
            self.dy = -self.dy
        self.x += self.dx
        self.y += self.dy

ballList = [Ball(10, 10), Ball(349, 10, "blue")]
for _ in range(3):
    for ball in ballList:
        ball.step(350, 150)
    print([(b.x, b.y) for b in ballList])
ballList.pop()  # remove last ball
print("balls left:", len(ballList))
