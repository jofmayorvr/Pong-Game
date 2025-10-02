import turtle as t
import random
import time

ISLINED = False

class MidLine():
    def __init__(self):
        midLine = t.Turtle()
        midLine.pencolor("white")
        midLine.pensize(2)
        midLine.penup()
        midLine.goto(0, -200)
        midLine.setheading(90)

        self.islined = ISLINED
        while self.islined == False:
            midLine.pendown()
            midLine.forward(10)
            midLine.penup()
            midLine.forward(10)
            if midLine.pos()[1] > 200:
                self.islined = True
