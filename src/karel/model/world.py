from random import shuffle

from core.model.world_base import WorldBase
from controller.command import Command
from tile import Tile, SetTile
from robot import Robot
from core.exceptions.command_not_found_exception import CommandNotFoundError

class KarelWorld(WorldBase):
    def __init__(self, robot=None, width=800, height=800):
        self.commands: dict[str, list[Command]] = {}
        self.main: list[Command] = None
        self.cursor = 0
        self.tiles: Tile = []
        self.robot: Robot = robot
        self.width = width
        self.height = height
        self.__color_seed = 200 # 8-bit number

    def set_robot(self, robot):
        self.robot = robot

    def set_tiles(self, columns, rows, start_pos: tuple[int], beepers: list[tuple[int]], walls: list[SetTile]):
        for i in range(columns):
            column = []
            for j in range(rows):
                column.append(Tile())
            self.tiles.append(column)

        # setting user defined walls
        for st in walls:
            self.tiles[st.x][st.y].set_wall_tuple(st.as_tuple())

        # setting user defined beeper
        for b in beepers:
            self.tiles[b[0]][b[1]].set_beeper(True)

        # setting user defined start location for robot
        self.tiles[start_pos[0]][start_pos[1]].set_robot(True)

    def set_main(self, main: list[Command]):
        self.main = main

    def move_robot(self, new_pos: tuple[int]):
        cur_pos = self.robot.get_position()
        self.tiles[cur_pos[0]][cur_pos[1]].set_robot(False)
        self.tiles[new_pos[0]][new_pos[1]].set_robot(True)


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

    def get_tile(self, x, y) -> Tile:
        return self.tiles[x][y]
    
    def step(self):
        self.main[self.cursor].execute()
        self.cursor += 1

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