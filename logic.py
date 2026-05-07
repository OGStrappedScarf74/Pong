from turtle import Turtle, Screen
import random
import time
from paddleo1 import Paddle
from ball import Ball


class Logic():
    def __init__(self, ball, paddle, scoreboard):
        self.ball = ball
        self.paddle = paddle
        self.scoreboard = scoreboard

    def score(self):
        if self.ball.xcor() > 290:
            self.scoreboard.lscore += 1
            self.scoreboard.update()
            self.ball.direction_one()

        if self.ball.xcor() < -290:
            self.scoreboard.rscore += 1
            self.scoreboard.update()
            self.ball.direction_two()

    def paddle_collision(self):
        for seg in self.paddle.lp:
            if self.ball.distance(seg) < 20:
                new_heading = 180 - self.ball.heading()
                self.ball.setheading(new_heading)
                self.ball.forward(25)
                return

        for seg in self.paddle.rp:
            if self.ball.distance(seg) < 20:
                new_heading = 180 - self.ball.heading()
                self.ball.setheading(new_heading)
                self.ball.forward(25)
                return

    def wall_collision(self):
        if self.ball.ycor() > 280:
            self.ball.sety(275)
            new_heading = 360 - self.ball.heading()
            self.ball.setheading(new_heading)

        if self.ball.ycor() < -280:
            self.ball.sety(-275)
            new_heading = 360 - self.ball.heading()
            self.ball.setheading(new_heading)

