from turtle import Turtle, Screen
import random
import time
from paddleo1 import Paddle
from ball import Ball
from logic import Logic
from scoreboard import Scoreboard
ball = Ball()
paddle = Paddle()
scoreboard = Scoreboard()
lgic = Logic(ball, paddle, scoreboard)
screen = Screen()
screen.tracer(0)
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("Pong")

screen.listen()
screen.onkey(paddle.move_up_for_left_paddle, "w")
screen.onkey(paddle.move_up_for_right_paddle, "Up")
screen.onkey(paddle.move_down_for_left_paddle, "s")
screen.onkey(paddle.move_down_for_right_paddle, "Down")

game_on = True

while game_on:
    screen.update()
    time.sleep(0.09)
    ball.move()


    lgic.wall_collision()
    lgic.paddle_collision()
    lgic.score()
















screen.exitonclick()