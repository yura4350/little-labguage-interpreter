from __future__ import annotations
import logging

class Cartesian:

    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y

    def __sub__(self, cartesian: Cartesian) -> Cartesian:
        return Cartesian(self.x - cartesian.x, self.y - cartesian.y)

    def __add__(self, cartesian: Cartesian) -> Cartesian:
        return Cartesian(self.x + cartesian.x, self.y + cartesian.y)

    def __mul__(self, scalar: float) -> Cartesian:
        return Cartesian(self.x * scalar, self.y * scalar)

    def __div__(self, scalar: float) -> Cartesian:
        try:
            return Cartesian(self.x / scalar, self.y / scalar)
        except ZeroDivisionError:
            logging.error(f"Error: tried to divide Cartesian: {self} by 0\n")
            raise ZeroDivisionError

    def __matmul__(self, cartesian: Cartesian) -> float:
        return self.x * cartesian.x + self.y * cartesian.y

    def __str__(self):
        return f"({self.x}, {self.y})"

    def as_int_tuple(self):
        return (int(self.x), int(self.y))