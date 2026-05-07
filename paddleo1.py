from turtle import Turtle, Screen
import random
import time

class Paddle(Turtle):
    def __init__(self):
        super().__init__()
        self.lp = []
        self.rp = []
        self.left_paddle()
        self.right_paddle()
        self.dotted_line()
        self.top_and_down_border()
    def dotted_line(self):
        self.penup()
        self.goto(0, 300)
        self.setheading(270)
        self.color("white")
        self.width(5)

        for _ in range(15):
            self.pendown()
            self.forward(20)
            self.penup()
            self.forward(20)

    def top_and_down_border(self):
        for x in range(-300, 310, 20):
            border_sq = Turtle("square")
            border_sq.penup()
            border_sq.color("white")
            border_sq.goto(x, 290)


        for x in range(-300, 310, 20):
            border_sq = Turtle("square")
            border_sq.penup()
            border_sq.color("white")
            border_sq.goto(x, -290)

    def left_paddle(self):
        coords = [[-280, 30], [-280, 10], [-280, -10], [-280, -30]]
        for pos in coords:
            pd = Turtle("square")
            pd.penup()
            pd.color("white")
            pd.goto(pos)
            self.lp.append(pd)

    def right_paddle(self):
        coords = [[280, 30], [280, 10], [280, -10], [280, -30]]
        for pos in coords:
            pd = Turtle("square")
            pd.penup()
            pd.color("white")
            pd.goto(pos)
            self.rp.append(pd)
    def move_up_for_left_paddle(self):
        for segment in self.lp:
            ny = segment.ycor() + 20
            segment.sety(ny)

    def move_down_for_left_paddle(self):
        for segment in self.lp:
            ny = segment.ycor() - 20
            segment.sety(ny)

    def move_up_for_right_paddle(self):
        for segment in self.rp:
            ny = segment.ycor() + 20
            segment.sety(ny)

    def move_down_for_right_paddle(self):
        for segment in self.rp:
            ny = segment.ycor() - 20
            segment.sety(ny)
