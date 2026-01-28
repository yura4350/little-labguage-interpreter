from __future__ import annotations
from enum import Enum
from math import sin, cos, radians
from random import random

MAX_RANGE: float = 4.0
MAX_RANGE_SQUARED: float = MAX_RANGE * MAX_RANGE
TAU: float = 0.5
TAU_SQUARED: float = TAU * TAU
WORLD_WIDTH: int = 800
WORLD_HEIGHT: int = 800

def cosdeg(theta: float) -> float:
		return cos(radians(theta))
	
def sindeg(theta: float) -> float:
		return sin(radians(theta))

def is_comment(line: str) -> bool:
	if line[0] == '#':
		return True
	return False

def match(lexeme: str) -> Token:
	lexeme = lexeme.lower()
	if lexeme == "move": return Token.MOVE
	if lexeme == "left": return Token.LEFT
	if lexeme == "right": return Token.RIGHT
	if lexeme == "infect": return Token.INFECT
	if lexeme == "ifempty": return Token.IFEMPTY
	if lexeme == "ifwall": return Token.IFWALL
	if lexeme == "ifsame": return Token.IFSAME
	if lexeme == "ifenemy": return Token.IFENEMY
	if lexeme == "ifrandom": return Token.IFRANDOM
	if lexeme == "go": return Token.GO
	else: return Token.ERROR

def string_to_num(string: str) -> int | float:
	if '.' in string:
		return float(string)
	return int(string)

def read_source(path: str) -> dict[int, tuple[Token, int | float]]:
	commands: dict[int, tuple[Token, int | float]] = {}
	inc: int = 1
	with open(path, 'r') as infile:
		for line in infile:
			if is_comment(line):
				continue
			lexemes = line.split()
			if len(lexemes) > 2: continue
			if len(lexemes) < 1: continue
			command = match(lexemes[0])
			if command == Token.ERROR: continue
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


class Cartesian():
	x = 0
	y = 0

	def __init__(self, x: float, y: float):
		self.x = x
		self.y = y

	def __sub__(self, cartesian: Cartesian) -> Cartesian:
		return Cartesian(self.x - cartesian.x, self.y - cartesian.y)
	
	def __add__(self, cartesian: Cartesian) -> Cartesian:
		return Cartesian(self.x + cartesian.x, self.y + cartesian.y)

	def __mul__(self, scalar: float) -> Cartesian:
		return Cartesian(self.x * scalar, self.y * scalar)

	def __matmul__(self, cartesian: Cartesian) -> float:
		return self.x * cartesian.x + self.y * cartesian.y
	
	def __str__(self):
		return f"({self.x}, {self.y})"


class Creature():
	species: str
	cursor: int
	coords: Cartesian
	theta: float


	def __init__(self, species: str, cartesian: Cartesian, theta: float = 0):
		self.species = species
		self.coords = cartesian
		self.theta = theta

	def get_species(self):
		return self.species
	
	def get_cursor(self):
		return self.cursor

	def get_x(self):
		return self.coords.x
	
	def get_y(self):
		return self.coords.y
	
	def get_coords(self):
		return self.coords
	
	def get_theta(self):
		return self.theta
	
	def set_species(self, species: str):
		self.species = species

	def set_cursor(self, cursor: int):
		self.cursor = cursor

	def move(self, cartesian: Cartesian):
		self.coords += cartesian

	def rotate(self, theta: float):
		self.theta += theta
	
	def dist_squared(self, other: Creature):
		return (self.coords.x - other.get_x()) ** 2 + (self.coords.y - other.get_y()) ** 2
		
	def max_range(self):
		return Cartesian(self.coords.x + MAX_RANGE * cosdeg(self.theta), self.coords.y - MAX_RANGE * sindeg(self.theta))
	
	def infect(self, creature: Creature) -> None:
		creature.set_species(self.species)

	def is_same(self, creature: Creature) -> bool:
		return self.get_species() == creature.get_species()

	# a creatures fov is a line of thickness tau directly infront of it that is MAX_RANGE long
	def sees(self, creature: Creature) -> bool:
		v = self.max_range() - self.coords
		a = creature.get_coords() - self.coords
		a_dot_v = a @ v
		v_dot_v = v @ v
		proj_a_to_v = v * (a_dot_v/v_dot_v)
		proj_compliment = a - proj_a_to_v

	
		h_squared = proj_a_to_v @ proj_a_to_v
		if h_squared > MAX_RANGE_SQUARED: return False
		d_squared = proj_compliment @ proj_compliment
		if d_squared > TAU_SQUARED: return False
		return True

	def sees_wall(self, world_width: int, world_height: int) -> bool:
		v = self.max_range()
		delta = Cartesian(TAU * cosdeg(self.theta - 90), -1 * TAU * sindeg(self.theta - 90))
		corner1 = v + delta
		corner2 = v - delta

		if (corner1.x >= world_width or 
	  		corner2.x >= world_width or 
			corner1.x <= 0 or 
			corner2.x <= 0 or 
			corner1.y >= world_height or 
			corner2.y >= world_height or 
			corner1.y <= 0 or 
			corner2.y <= 0):
			return True
		return False

def main():
	paths: list[str] = []
	species_names: list[str] = []
	commands: dict[str, dict[int, tuple[Token, int | float]]] = {}
	for i in range(len(paths)):
		commands[species_names[i]] = read_source(paths[i])
	steps: int = 0
	creatures: list[Creature] = [] 
	while(steps < 100):
		for creature in creatures:
			cur = commands[creature.get_species()][creature.get_cursor()]
			if cur[0] == Token.MOVE:
				# if move would overlap characters or send character outside world then this should do nothing
				creature.move(Cartesian(cur[1] * cosdeg(creature.theta), -1 * cur[1] * sindeg(creature.theta)))
			if cur[0] == Token.LEFT:
				creature.rotate(cur[1])
			if cur[0] == Token.RIGHT:
				creature.rotate(-1 * cur[1])
			if cur[0] == Token.INFECT:
				for i in creatures:
					if creature.sees(i):
						creature.infect(i)
			if cur[0] == Token.IFEMPTY:
				for i in creatures:
					if creature.sees(i):
						creature.set_cursor(int(cur[1]))
						continue
			if cur[0] == Token.IFWALL:
				if creature.sees_wall(WORLD_WIDTH, WORLD_HEIGHT):
					creature.set_cursor(int(cur[1]))
					continue
			if cur[0] == Token.IFSAME:
				for i in creatures:
					if creature.sees(i) and i.is_same(creature):
						creature.set_cursor(int(cur[1]))
						continue
			if cur[0] == Token.IFENEMY:
				for i in creatures:
					if creature.sees(i) and not i.is_same(creature):
						creature.set_cursor(int(cur[1]))
						continue
			if cur[0] == Token.IFRANDOM:
				if random() >= .5:
					creature.set_cursor(int(cur[1]))
					continue
			if cur[0] == Token.GO:
				creature.set_cursor(int(cur[1]))
				continue


		steps += 1

	

