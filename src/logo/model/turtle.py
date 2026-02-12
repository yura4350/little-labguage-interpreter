from math import sin, cos, radians
from src.core.model.entity_base import EntityBase

class Turtle(EntityBase):
    """
    Main class for the Turtle object.
    """

    def __init__(self, id=0, x=0, y=0, heading=0, visible=True, is_pen_down=True):
        self.x = x
        self.y = y
        self.heading = heading
        self.is_pen_down = is_pen_down
        self.id = id
        self.visible = visible
        self.stamp_requested = False

    def move(self, value):
        rad = radians(self.heading)
        dx = value * cos(rad)
        dy = value * sin(rad)
        self.x += dx
        self.y += dy

    def rotate(self, value):
        self.heading = (self.heading + value) % 360

    def get_position(self):
        return (self.x, self.y)

    def get_heading(self):
        return self.heading

    def set_pen_down(self, is_pen_down):
        self.is_pen_down = bool(is_pen_down)

    def set_visible(self, is_visible):
        self.visible = bool(is_visible)