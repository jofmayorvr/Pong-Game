import turtle as t
import random
import time

class Score2Board(t.Turtle):
    def __init__(self, score):
        super().__init__()
        self.score = score
        self.penup()
        self.goto(x=-30, y=130)
        self.color("white")
        self.hideturtle()
        self.write(score, align="center", font=("Arial", 50, "bold"))
