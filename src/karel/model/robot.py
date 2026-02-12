from __future__ import annotations

import logging
from core.model.entity_base import EntityBase
from controller.tokens import TestToken
from world import KarelWorld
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
        self.__test_map = {
            TestToken.FRONT_BLOCKED: self.test_front_blocked,
            TestToken.FRONT_CLEAR: self.test_front_clear,
            TestToken.HAVE_BEEPERS: self.test_have_beepers,
            TestToken.HAVE_NO_BEEPERS: self.test_have_no_beepers,
            TestToken.NOT_ON_BEEPER: self.test_not_on_beeper,
            TestToken.ON_BEEPER: self.test_on_beeper
        }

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

    def test_front_blocked(self, world: KarelWorld):
        if self.heading == 0:
            return world.get_tile(self.x+1, self.y).wallleft or world.get_tile(self.x, self.y).wallright
        elif self.heading == 90:
            return world.get_tile(self.x, self.y+1).walldown or world.get_tile(self.x, self.y).wallup
        elif self.heading == 180:
            return world.get_tile(self.x-1, self.y).wallright or world.get_tile(self.x, self.y).wallleft
        elif self.heading == 270:
            return world.get_tile(self.x, self.y-1).wallup or world.get_tile(self.x, self.y).walldown
    
    def test_front_clear(self, world: KarelWorld):
        return not self.test_front_blocked(world)

    def test_on_beeper(self, world: KarelWorld):
        return world.get_tile().beeper
    
    def test_not_on_beeper(self, world: KarelWorld):
        return not self.test_on_beeper(world)

    def test_have_beepers(self):
        return self.__num_beepers > 0
    
    def test_have_no_beepers(self):
        return self.__num_beepers == 0
    
    def get_test(self, test: TestToken) -> function:
        return self.__test_map[test]
    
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
