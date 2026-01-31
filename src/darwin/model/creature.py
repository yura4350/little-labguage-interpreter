from __future__ import annotations

from .cartesian import Cartesian
from .math_help import *
from turtle import Turtle
import logging

class Creature:
    """Represents a creature for a Darwin simulation"""
    def __init__(
        self,
        species: str,
        num_commands: int,
        cartesian: Cartesian,
        theta: float = 0,
        color="red",
    ):
        self.__species: str = species
        self.__cursor: int = 1
        self.__num_commands: int = num_commands
        self.__turtle = Turtle()
        self.__turtle.penup()
        self.__turtle.goto(cartesian.as_int_tuple())
        self.__turtle.setheading(theta)
        self.__turtle.color(color, color)

    def set_params(self, **kwargs):
        """Reset the the fields of a creature object"""
        for key, value in kwargs.items():
            if "_Creature__" + key not in vars(self):
                logging.error("Tried to reset invalid creature field: {key}")
                raise ValueError(f"Tried to reset invalid creature field: {key}")
            else:
                setattr(self, "_Creature__" + key, value)

    def get_species(self):
        return self.__species

    def get_cursor(self):
        return self.__cursor

    def get_x(self):
        return self.__turtle.xcor()

    def get_y(self):
        return self.__turtle.ycor()

    def get_coords(self) -> Cartesian:
        return Cartesian(self.get_x(), self.get_y())

    def get_theta(self):
        return self.__turtle.heading()

    def set_species(self, species: str):
        self.__species = species

    def set_cursor(self, cursor: int):
        self.__cursor = cursor

    def inc_cursor(self):
        """Increments the creature's cursor by one and loops around to 1 if it exceeds the length of the creature's program"""
        self.__cursor += 1
        if self.__cursor >= self.__num_commands:
            self.__cursor = 1

    def move(self, distance):
        """Moves a creature forward in the direction it's facing"""
        self.__turtle.forward(distance)

    def rotate(self, theta: float):
        """Rotates a creature by the given degrees. Positive theta is clockwise, negative theta is counterclockwise"""
        if theta < 0:
            self.__turtle.right(theta)
        else:
            self.__turtle.left(theta)

    def dist_squared(self, other: Creature):
        """Returns the squared distance to another creature"""
        return (self.get_x() - other.get_x()) ** 2 + (self.get_y() - other.get_y()) ** 2

    def max_range(self):
        """Returns the location of the edge of the creatures FOV"""
        return Cartesian(
            self.get_x() + MAX_RANGE * cosdeg(self.get_theta()),
            self.get_y() + MAX_RANGE * sindeg(self.get_theta()),
        )

    def infect(self, creature: Creature) -> None:
        creature.set_species(self.__species)

    def is_same(self, creature: Creature) -> bool:
        return self.get_species() == creature.get_species()

    # a creatures fov is a line of thickness tau directly infront of it that is MAX_RANGE long
    def sees(self, creature: Creature) -> bool:
        """Determines if another creature is in the creature's FOV"""
        v = self.max_range() - self.get_coords()
        a = creature.get_coords() - self.get_coords()
        a_dot_v = a @ v
        v_dot_v = v @ v
        proj_a_to_v = v * (a_dot_v / v_dot_v)
        proj_compliment = a - proj_a_to_v

        h_squared = proj_a_to_v @ proj_a_to_v
        if h_squared > MAX_RANGE_SQUARED:
            return False
        d_squared = proj_compliment @ proj_compliment
        if d_squared > TAU_SQUARED:
            return False
        return True

    def sees_wall(self, world_width: int, world_height: int) -> bool:
        """Determines if an edge of the world is in the creature's FOV"""
        v = self.max_range()
        delta = Cartesian(
            TAU * cosdeg(self.get_theta() - 90), TAU * sindeg(self.get_theta() - 90)
        )
        corner1 = v + delta
        corner2 = v - delta

        if (
            corner1.x >= HALF_WORLD_DIM
            or corner2.x >= HALF_WORLD_DIM
            or corner1.x <= HALF_WORLD_DIM
            or corner2.x <= HALF_WORLD_DIM
            or corner1.y >= HALF_WORLD_DIM
            or corner2.y >= HALF_WORLD_DIM
            or corner1.y <= HALF_WORLD_DIM
            or corner2.y <= HALF_WORLD_DIM
        ):
            return True
        return False