from random import shuffle

from core.model.world_base import WorldBase
from controller.command import Command
from tile import Tile
from core.exceptions.command_not_found_exception import CommandNotFoundError

class KarelWorld(WorldBase):
    def __init__(self, robot=None, width=800, height=800):
        self.commands: dict[str, list[Command]] = {}
        self.tiles = []
        self.robot = robot
        self.width = width
        self.height = height
        self.__color_seed = 200 # 8-bit number

    def set_robot(self, robot):
        self.robot = robot

    def set_tiles(self, columns, rows):
        for i in range(columns):
            column = []
            for j in range(rows):
                column.append(Tile())
            self.tiles.append(column)


    def add_command(self, name: str, body: list[Command]):
        self.commands[name] = body

    def get_command(self, name: str):
        try:
            return self.commands[name]
        except KeyError:
            raise CommandNotFoundError("Error: Tried to use a command that was not defined.")

    def get_width(self):
        return self.width

    def get_height(self):
        return self.height

    def get_tile(self, x, y):
        return self.tiles[x][y]

    # Von Neumann PRNG algorithm with 8bit seed
    def __von_neumann(self):
        out = ((self.__color_seed * self.__color_seed) & (0b111111110000)) >> 4
        self.__color_seed = out
        return out
    
    def __random_color(self):
        red = self.__von_neumann()
        green = self.__von_neumann()
        blue = self.__von_neumann()
        return '#' + hex((red << 16) + (green << 8) + blue)[2:]