from turtle import *


class TurtleView:
    """
    Class for a single Turtle object
    """

    def __init__(self, turtle_id, default_shape=None):
        self.turtle_id = turtle_id
        self.t = Turtle()
        self.t.hideturtle()
        self.t.speed(0)
        self._initialized = False
        self.t.penup()  # start safe

        if default_shape:
            self.t.shape(default_shape)

    def update(self, state):
        """
        Takes a Model (TurtleState) and updates the visual turtle
        """

        if state.visible:
            self.t.showturtle()
        else:
            self.t.hideturtle()

        if not self._initialized:
            self.t.penup()
            self.t.setheading(state.heading)
            self.t.goto(state.x, state.y)
            self._initialized = True
        else:
            if state.is_pen_down:
                self.t.pendown()
            else:
                self.t.penup()
            self.t.setheading(state.heading)
            self.t.goto(state.x, state.y)
    def stamp(self):
        """
        Leaves a permanent copy of the turtle's current shape
        on the canvas at the current position.
        """
        self.t.stamp()
