from turtle import Turtle, Screen
import random
import time


class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color("white")
        self.penup()

    def move(self):
        self.forward(20)

    def direction_one(self):
        self.goto(0, 0)
        self.setheading(random.randint(150, 210))

    def direction_two(self):
        self.goto(0, 0)
        self.setheading(random.randint(-30, 30))