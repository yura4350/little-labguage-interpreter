from enum import Enum
from math import sin, cos, radians
from random import random
import pygame

MAX_RANGE = 4
MAX_RANGE_SQUARED = 16
WORLD_WIDTH = 800
WORLD_HEIGHT = 800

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


class Creature():
	species = ''
	x = 0
	y = 0
	theta = 0


	def __init__(self, species, x, y, theta=0):
		self.species = species
		self.x = x
		self.y = y
		self.theta = theta

	def get_x(self):
		return self.x
	
	def get_y(self):
		return self.y
	
	def get_theta(self):
		return self.theta
	
	def set_species(self, species):
		self.species = species

	def inc_x(self, delta):
		self.x += delta

	def inc_y(self, delta):
		self.y += delta
	
	def dist_squared(self, other):
		return (self.x - other.get_x) ** 2 + (self.y - other.get_y) ** 2
	
	def dist_squared(self, x, y):
		return (self.x - x) ** 2 + (self.y - y) ** 2
		
	def max_range(self):
		return (self.x + MAX_RANGE * cos(self.theta), self.y - MAX_RANGE * sin(self.theta))
	
	def infect(self, creature):
		creature.set_species(self.species)

	# need function to calculate if another creature is in range or not
	def sees(self, creature) -> bool:
		"do something"


def is_comment(line):
	if line[0] == '#':
		return True
	return False

def match(lexeme):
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

def string_to_num(string):
	i = int(string)
	f = float(string)
	if i == f: return i
	else: return f

def read_source(path):
	commands = {}
	inc = 1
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

def main():
	path = ""
	commands = read_source(path)
	cursor = 1
	timer = 0
	creatures: list[Creature] = [] 
	while(timer < 100):
		for creature in creatures:
			cur = commands[cursor]
			if cur[0] == Token.MOVE:
				# if move would overlap characters or send character outside world then this should do nothing
				creature.inc_x(cur[1] * cos(radians(theta + 90)))
				creature.inc_y(-1 * cur[1] * sin(radians(theta + 90)))
			if cur[0] == Token.LEFT:
				theta += cur[1]
			if cur[0] == Token.RIGHT:
				theta -= cur[1]
			if cur[0] == Token.INFECT:
				for i in creatures:
					if creature.sees(i):
						creature.infect(i)
			if cur[0] == Token.IFEMPTY:
				for i in creatures:
					if creature.sees(i):
						cursor = cur[1]
			if cur[0] == Token.IFWALL:
				x = creature.get_x() + cos(radians(theta))
				y = creature.get_y() - sin(radians(theta))
				if x >= WORLD_WIDTH or x <= 0 or y >= WORLD_HEIGHT or y <= 0:
					cursor = cur[1]
			if cur[0] == Token.IFSAME:
				for i in creatures:
					if creature.sees(i):
						creature.infect(i)
			if cur[0] == Token.IFENEMY:
				"do something"
			if cur[0] == Token.IFRANDOM:
				if random() >= .5:
					cursor = cur[1]
					continue
			if cur[0] == Token.GO:
				cursor = cur[1]
				continue


		cursor += 1
		timer += 1

	

