from __future__ import annotations

import logging
from src.core.model.entity_base import EntityBase
from src.karel.controller.tokens import KarelTestToken
from src.karel.model.math_help import *

class Robot(EntityBase):
    """Represents a Karel robot (model-only state)."""
    def __init__(
        self,
        x,
        y,
        heading,
        color,
        shape,
        bag,
        blocksize
    ):
        self.x = x
        self.y = y
        self.heading = heading
        self.shape = shape
        self.color = color
        self.blocksize = blocksize
        self.__num_beepers = bag
        self.__test_map = {
            KarelTestToken.FRONT_BLOCKED: self.test_front_blocked,
            KarelTestToken.FRONT_CLEAR: self.test_front_clear,
            KarelTestToken.HAVE_BEEPERS: self.test_have_beepers,
            KarelTestToken.HAVE_NO_BEEPERS: self.test_have_no_beepers,
            KarelTestToken.NOT_ON_BEEPER: self.test_not_on_beeper,
            KarelTestToken.ON_BEEPER: self.test_on_beeper
        }

    # EntityBase API
    def move(self):
        self.x += cosdeg(self.heading) * self.blocksize
        self.y += sindeg(self.heading) * self.blocksize

    def rotate(self):
        self.heading = (self.heading + 90) % 360

    def pick_beeper(self):
        self.__has_beeper += 1
    
    def put_beeper(self):
        if self.__num_beepers > 0:
            self.__num_beepers -= 1

    def test_front_blocked(self, world):
        if self.heading == 0:
            return world.get_tile(self.x+1, self.y).wallleft or world.get_tile(self.x, self.y).wallright
        elif self.heading == 90:
            return world.get_tile(self.x, self.y+1).walldown or world.get_tile(self.x, self.y).wallup
        elif self.heading == 180:
            return world.get_tile(self.x-1, self.y).wallright or world.get_tile(self.x, self.y).wallleft
        elif self.heading == 270:
            return world.get_tile(self.x, self.y-1).wallup or world.get_tile(self.x, self.y).walldown
    
    def test_front_clear(self, world):
        return not self.test_front_blocked(world)

    def test_on_beeper(self, world):
        return world.get_tile().beeper
    
    def test_not_on_beeper(self, world):
        return not self.test_on_beeper(world)

    def test_have_beepers(self):
        return self.__num_beepers > 0
    
    def test_have_no_beepers(self):
        return self.__num_beepers == 0
    
    def get_test(self, test: KarelTestToken) -> function:
        return self.__test_map[test]
    
    def get_position(self) -> tuple[float, float]:
        return (self.x, self.y)

    def get_heading(self) -> float:
        return self.heading
    
    def get_shape(self) -> str:
        return self.shape

    # --- Existing API used elsewhere ---
    def set_params(self, **kwargs):
        """Reset fields of a robot object."""
        for key, value in kwargs.items():
            if "_Creature__" + key not in vars(self):
                logging.error("Tried to reset invalid creature field: {key}")
                raise ValueError(f"Tried to reset invalid creature field: {key}")
            else:
                setattr(self, "_Creature__" + key, value)
