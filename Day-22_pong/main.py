import turtle as t
import random
import time
from Midline import MidLine
import Player1
import Player2
from Ball import Ball
import Score1Board
import Score2Board

screen = t.Screen()
screen.setup(width=700, height=400)
screen.bgcolor("black")
screen.title("Pong")
screen.tracer(0)

score = 0
score1 = 0

speed = 0

mid_line = MidLine()

score_board = Score1Board.Score1Board(score)
score_board2 = Score2Board.Score2Board(score1)

ball = Ball()

player_1 = Player1.Player()
player_2 = Player2.Player2()

screen.listen()
screen.onkeypress(fun=player_1.up, key="Up")
screen.onkeypress(fun=player_1.down, key="Down")
screen.onkeypress(fun=player_2.up2, key="w")
screen.onkeypress(fun=player_2.down2, key="s")

while True:
    time.sleep(0.1)
    screen.update()
    ball.ball_move()
    if ball.ycor() > 190 or ball.ycor() < -190:
        ball.bounce()

    YDistance = abs(ball.ycor() - player_1.ycor())
    XDistance = abs(ball.xcor() - player_1.xcor())

    YDifference2 = abs(ball.ycor() - player_2.ycor())
    XDifference2 = abs(ball.xcor() - player_2.xcor())

    if YDistance < 40 and XDistance < 20 or YDifference2 < 40 and XDifference2 < 20:
        ball.collision()

    ball.ball_won()

    score = ball.score
    if score > score_board.score:
        score_board.clear()
        score_board = Score1Board.Score1Board(score)
    score1 = ball.score1
    if score1 > score_board2.score:
        score_board2.clear()
        score_board2 = Score2Board.Score2Board(score1)

screen.exitonclick()