from math import sin, cos, radians


class Turtle:
    """
    Main class for the Turtle object
    """

    def __init__(self, id=0, x=0, y=0, heading=0, visible=True, is_pen_down=True):
        self.x = x
        self.y = y
        self.heading = heading
        self.is_pen_down = is_pen_down
        self.id = id
        self.visible = True

    def move(self, value):
        """
        Records movement of the turtle.
        x, y are calculating according to the direction and magnitude of the movement
        """
        # Convert degrees to radians for Python's math functions
        rad = radians(self.heading)

        dx = value * cos(rad)
        dy = value * sin(rad)

        self.x += dx
        self.y += dy

    def turn(self, value):
        """
        Records a turn for the turtle
        """
        self.heading = (self.heading + value) % 360

    def set_pen_down(self, is_pen_down):
        """
        Sets the pen state of an object
        """
        if is_pen_down:
            self.is_pen_down = True
        else:
            self.is_pen_down = False

    def set_visible(self, is_visible):
        """Updates the visibility status."""
        self.visible = is_visible


"""
Function returning cosine of an angle in degrees
"""


def cosdeg(theta: float) -> float:
    return cos(radians(theta))


"""
Function return sin of an angle in degrees
"""


def sindeg(theta: float) -> float:
    return sin(radians(theta))
