from turtle import Turtle
from ..model.robot import Robot

class RobotView:
    def __init__(self, color="red"):
        self.t = Turtle()
        self.t.penup()
        self.t.color(color, color)

    def update(self, robot: Robot):
        self.t.setheading(robot.heading)
        self.t.goto(robot.x, robot.y)
        self.t.shape(robot.get_shape())