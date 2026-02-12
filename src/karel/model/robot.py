from __future__ import annotations

import logging
from core.model.entity_base import EntityBase
from math_help import *

class Robot(EntityBase):
    """Represents a Karel robot (model-only state)."""
    def __init__(
        self,
        x,
        y,
        heading
    ):
        self.x = x
        self.y = y
        self.heading = heading
        self.__num_beepers = 0

    # EntityBase API
    def move(self, value: float):
        self.x += cosdeg(self.heading)
        self.y += sindeg(self.heading)

    def rotate(self, value: float):
        self.heading = (self.heading + 90) % 360

    def pick_beeper(self):
        self.__has_beeper += 1
    
    def put_beeper(self):
        if self.__num_beepers > 0:
            self.__num_beepers -= 1

    def test_front_blocked(self):
        raise NotImplementedError
    
    def test_front_clear(self):
        raise NotImplementedError

    def test_on_beeper(self):
        raise NotImplementedError
    
    def test_not_on_beeper(self):
        raise NotImplementedError

    def test_have_beepers(self):
        return self.__num_beepers > 0
    
    def test_have_no_beepers(self):
        return self.__num_beepers == 0
    
    def get_position(self) -> tuple[float, float]:
        return (self.x, self.y)

    def get_heading(self) -> float:
        return self.heading

    # --- Existing API used elsewhere ---
    def set_params(self, **kwargs):
        """Reset fields of a robot object."""
        for key, value in kwargs.items():
            if "_Creature__" + key not in vars(self):
                logging.error("Tried to reset invalid creature field: {key}")
                raise ValueError(f"Tried to reset invalid creature field: {key}")
            else:
                setattr(self, "_Creature__" + key, value)
