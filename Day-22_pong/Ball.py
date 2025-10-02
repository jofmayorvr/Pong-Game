import turtle as t
import random
import time

SCORE = 0

class Ball(t.Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color("white")
        self.penup()
        self.x_move = 10
        self.y_move = 10
        self.score = SCORE
        self.score1 = SCORE

    def ball_move(self):
        new_x = self.xcor() + self.x_move
        new_y = self.ycor() + self.y_move
        self.goto(new_x, new_y)

    def bounce(self):
        self.y_move *= -1

    def collision(self):
        self.x_move *= -1

    def ball_won(self):
        if self.xcor() > 350:
            time.sleep(0.1)
            self.goto(0, 0)
            self.score += 1

        elif self.xcor() < -350:
            time.sleep(0.1)
            self.goto(0, 0)
            self.score1 += 1
