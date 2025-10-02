import turtle as t
import random
import time

class Player2(t.Turtle):
    def __init__(self):
        super().__init__()

        self.shape("square")
        self.color("white")
        self.penup()
        self.goto(x=285, y=0)
        self.shapesize(stretch_wid=5, stretch_len=1)

    def up2(self):
        if self.ycor() > 200:
            self.goto(x=285, y=200)
        else:
            self.sety(self.ycor() + 20)

    def down2(self):
        if self.ycor() < -200:
            self.goto(x=285, y=-200)
        else:
            self.sety(self.ycor() - 20)
