from __future__ import annotations
from enum import Enum
from math import sin, cos, radians
from random import random
import turtle
import time


MAX_RANGE: float = 4.0
MAX_RANGE_SQUARED: float = MAX_RANGE * MAX_RANGE
TAU: float = 0.5
TAU_SQUARED: float = TAU * TAU
HALF_WORLD_DIM = 400
WORLD_WIDTH: int = HALF_WORLD_DIM * 2
WORLD_HEIGHT: int = HALF_WORLD_DIM * 2
STEP_LENGTH: float = 0.05

screen = turtle.Screen()


def config_screen(s=screen):
    s.canvheight = WORLD_HEIGHT
    s.canvwidth = WORLD_WIDTH


def cosdeg(theta: float) -> float:
    return cos(radians(theta))


def sindeg(theta: float) -> float:
    return sin(radians(theta))


def is_comment(line: str) -> bool:
    if line[0] == "#":
        return True
    return False


def match(lexeme: str) -> Token:
    lexeme = lexeme.lower()
    if lexeme == "move":
        return Token.MOVE
    if lexeme == "left":
        return Token.LEFT
    if lexeme == "right":
        return Token.RIGHT
    if lexeme == "infect":
        return Token.INFECT
    if lexeme == "ifempty":
        return Token.IFEMPTY
    if lexeme == "ifwall":
        return Token.IFWALL
    if lexeme == "ifsame":
        return Token.IFSAME
    if lexeme == "ifenemy":
        return Token.IFENEMY
    if lexeme == "ifrandom":
        return Token.IFRANDOM
    if lexeme == "go":
        return Token.GO
    else:
        return Token.ERROR


def string_to_num(string: str) -> int | float:
    if "." in string:
        return float(string)
    return int(string)


def read_source(path: str) -> dict[int, tuple[Token, int | float]]:
    commands: dict[int, tuple[Token, int | float]] = {}
    inc: int = 1
    with open(path, "r") as infile:
        for line in infile:
            if is_comment(line):
                continue
            lexemes = line.split()
            if len(lexemes) > 2:
                continue
            if len(lexemes) < 1:
                continue
            command = match(lexemes[0])
            if command == Token.ERROR:
                continue
            if command == Token.INFECT:
                arg = 0
            else:
                arg = string_to_num(lexemes[1])
            commands[inc] = (command, arg)
            inc += 1
    return commands


class Token(Enum):
    MOVE = 0
    LEFT = 1
    RIGHT = 2
    INFECT = 3
    IFEMPTY = 4
    IFWALL = 5
    IFSAME = 6
    IFENEMY = 7
    IFRANDOM = 8
    GO = 9
    ERROR = 10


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
            print(f"Error: tried to divide Cartesian: {self} by 0\n")
            raise ZeroDivisionError

    def __matmul__(self, cartesian: Cartesian) -> float:
        return self.x * cartesian.x + self.y * cartesian.y

    def __str__(self):
        return f"({self.x}, {self.y})"

    def as_int_tuple(self):
        return (int(self.x), int(self.y))


class Creature:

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
        self.__turtle = turtle.Turtle()
        self.__turtle.penup()
        self.__turtle.goto(cartesian.as_int_tuple())
        self.__turtle.setheading(theta)
        self.__turtle.color(color, color)

    def set_params(self, **kwargs):
        for key, value in kwargs.items():
            if "_Creature__" + key not in vars(self):
                raise ValueError(f"Invalid field {key}")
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
        self.__cursor += 1
        if self.__cursor >= self.__num_commands:
            self.__cursor = 1

    def move(self, distance):
        self.__turtle.forward(distance)

    def rotate(self, theta: float):
        if theta < 0:
            self.__turtle.right(theta)
        else:
            self.__turtle.left(theta)

    def dist_squared(self, other: Creature):
        return (self.get_x() - other.get_x()) ** 2 + (self.get_y() - other.get_y()) ** 2

    def max_range(self):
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


def main():
    log = open("log.txt", "w")

    paths: list[str] = [
        "testing/marcher.darwin",
        "testing/complete.darwin",
        "testing/turner.darwin",
    ]
    species_names: list[str] = ["marcher", "complete", "turner"]
    commands: dict[str, dict[int, tuple[Token, int | float]]] = {}

    creatures: list[Creature] = [
        Creature("marcher", 2, Cartesian(100, 100)),
        Creature("complete", 10, Cartesian(200, 200)),
        Creature("turner", 11, Cartesian(-300, 300)),
        Creature("turner", 11, Cartesian(300, -300)),
        Creature("turner", 11, Cartesian(-300, -300)),
        Creature("turner", 11, Cartesian(-150, -150)),
        Creature("turner", 11, Cartesian(-171, -131)),
        Creature("turner", 11, Cartesian(-195, -211)),
    ]

    for i in range(len(paths)):
        commands[species_names[i]] = read_source(paths[i])

    config_screen()

    steps: int = 0
    start = time.time()
    while steps < 10000:
        timer = time.time()
        if timer - start < STEP_LENGTH:
            time.sleep(STEP_LENGTH - (timer - start))
        start = time.time()

        for creature in creatures:
            cur = commands[creature.get_species()][creature.get_cursor()]
            if cur[0] == Token.MOVE:
                # if move would overlap characters or send character outside world then this should do nothing
                creature.move(cur[1])
                log.write(f"{creature.get_species()}: {creature.get_theta()}\n")
            elif cur[0] == Token.LEFT:
                creature.rotate(cur[1])
            elif cur[0] == Token.RIGHT:
                creature.rotate(-1 * cur[1])
            elif cur[0] == Token.INFECT:
                for i in creatures:
                    if creature.sees(i):
                        creature.infect(i)
            elif cur[0] == Token.IFEMPTY:
                for i in creatures:
                    if creature.sees(i):
                        creature.set_cursor(int(cur[1]) - 1)
            elif cur[0] == Token.IFWALL:
                if creature.sees_wall(WORLD_WIDTH, WORLD_HEIGHT):
                    creature.set_cursor(int(cur[1]) - 1)
            elif cur[0] == Token.IFSAME:
                for i in creatures:
                    if creature.sees(i) and i.is_same(creature):
                        creature.set_cursor(int(cur[1]) - 1)
            elif cur[0] == Token.IFENEMY:
                for i in creatures:
                    if creature.sees(i) and not i.is_same(creature):
                        creature.set_cursor(int(cur[1]) - 1)
            elif cur[0] == Token.IFRANDOM:
                if random() >= 0.5:
                    creature.set_cursor(int(cur[1]) - 1)
            elif cur[0] == Token.GO:
                creature.set_cursor(int(cur[1]) - 1)
            creature.inc_cursor()

        steps += 1


if __name__ == "__main__":
    main()
