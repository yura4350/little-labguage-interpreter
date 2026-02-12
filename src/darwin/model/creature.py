from __future__ import annotations

import logging
from src.core.model.entity_base import EntityBase
from .cartesian import Cartesian
from .math_help import *

class Creature(EntityBase):
    """Represents a creature for a Darwin simulation (model-only state)."""
    def __init__(
        self,
        species: str,
        num_commands: int,
        cartesian: Cartesian,
        theta: float = 0,
        vision_range: int = 1,
        vision_width: float = 1,
        color: str = "red",
        shape: str = "triangle"
    ):
        self.__species: str = species
        self.__cursor: int = 1
        self.__num_commands: int = num_commands
        self.x = floor(cartesian.x) + 0.5
        self.y = floor(cartesian.y) + 0.5
        self.heading = theta
        self.range = vision_range
        self.half_vision_width = vision_width / 2
        self.color = color
        self.shape = shape

    # EntityBase API
    def move(self, value: float):
        self.x += round(value * cosdeg(self.heading))
        self.y += round(value * sindeg(self.heading))

    def rotate(self, value: float):
        self.heading = (self.heading + value) % 360

    def get_position(self) -> tuple[float, float]:
        return (self.x, self.y)

    def get_heading(self) -> float:
        return self.heading

    # --- Existing API used elsewhere ---
    def set_params(self, **kwargs):
        """Reset fields of a creature object."""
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
        return self.x

    def get_y(self):
        return self.y

    def get_coords(self) -> Cartesian:
        return Cartesian(self.x, self.y)

    def get_theta(self):
        return self.heading
    
    def get_vision_width(self):
        return self.half_vision_width * self.half_vision_width
    
    def get_shape(self):
        return self.shape

    def set_species(self, species: str):
        self.__species = species

    def set_cursor(self, cursor: int):
        self.__cursor = cursor

    def set_color(self, color: str):
        self.color = color

    def set_shape(self, shape: str):
        self.shape = shape

    def set_num_commands(self, num_commands: int):
        self.__num_commands = num_commands

    def inc_cursor(self):
        """Increments cursor and loops to 1 if past program end."""
        self.__cursor += 1
        if self.__cursor >= self.__num_commands:
            self.__cursor = 1

    def dist_squared(self, other: Creature):
        """Returns the squared distance to another creature."""
        return (self.get_x() - other.get_x()) ** 2 + (self.get_y() - other.get_y()) ** 2
    
    def max_range(self) -> Cartesian:
        """Returns the location of the edge of the creature's FOV."""
        return Cartesian(self.get_x() + self.range * cosdeg(self.get_theta()), self.get_y() + self.range * sindeg(self.get_theta()))

    def infect(self, creature: Creature) -> None:
        creature.set_species(self.__species)

    def is_same(self, creature: Creature) -> bool:
        return self.get_species() == creature.get_species()

    # A creature's FOV is a line of thickness tau directly in front of it
    def sees(self, creature: Creature) -> bool:
        """Determines if another creature is in the creature's FOV."""
        v = self.max_range() - self.get_coords()
        a = creature.get_coords() - self.get_coords()
        a_dot_v = a @ v
        v_dot_v = v @ v
        proj_a_to_v = v * (a_dot_v / v_dot_v)
        proj_compliment = a - proj_a_to_v

        h_squared = proj_a_to_v @ proj_a_to_v
        if h_squared > self.range * self.range:
            return False
        d_squared = proj_compliment @ proj_compliment
        if d_squared > self.half_vision_width * self.half_vision_width:
            return False
        return True

    def sees_wall(self, world_width: int, world_height: int) -> bool:
        """Determines if an edge of the world is in the creature's FOV."""
        v = self.max_range()
        delta = Cartesian(
            TAU * cosdeg(self.get_theta() - 90), TAU * sindeg(self.get_theta() - 90)
        )
        corner1 = v + delta
        corner2 = v - delta

        half_w = world_width / 2
        half_h = world_height / 2

        if (
            corner1.x >= half_w
            or corner2.x >= half_w
            or corner1.x <= -half_w
            or corner2.x <= -half_w
            or corner1.y >= half_h
            or corner2.y >= half_h
            or corner1.y <= -half_h
            or corner2.y <= -half_h
        ):
            return True
        return False