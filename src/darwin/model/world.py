from .creature import Creature
from src.darwin.controller.darwin_tokens import Token
from random import random, shuffle

class World:
    """Class that stores all of the creatures as well as details for the world"""
    
    def __init__(self, commands, width, height):
        self.__creatures: list[Creature] = []
        self.__width = 800
        self.__height = 800
        self.__commands = commands
    
    def get_width(self):
        return self.__width
    
    def get_height(self):
        return self.__height
      
    def set_creatures(self, creatures: list[Creature]) -> None:
        """Adds a creature to the world"""
        self.__creatures = creatures
        
    def interpret(self, creature):
        """Interprets a darwin commands and performs the appropriate action on the given creature"""
        cur = self.__commands[creature.get_species()][creature.get_cursor()]
        if cur[0] == Token.MOVE:
            # if move would overlap characters or send character outside world then this should do nothing
            creature.move(cur[1])
        elif cur[0] == Token.LEFT:
            creature.rotate(cur[1])
        elif cur[0] == Token.RIGHT:
            creature.rotate(-1 * cur[1])
        elif cur[0] == Token.INFECT:
            for i in self.__creatures:
                if creature.sees(i):
                    creature.infect(i)
        elif cur[0] == Token.IFEMPTY:
            for i in self.__creatures:
                if creature.sees(i):
                    creature.set_cursor(int(cur[1]) - 1)
        elif cur[0] == Token.IFWALL:
            if creature.sees_wall(self.__width, self.__height):
                creature.set_cursor(int(cur[1]) - 1)
        elif cur[0] == Token.IFSAME:
            for i in self.__creatures:
                if creature.sees(i) and i.is_same(creature):
                    creature.set_cursor(int(cur[1]) - 1)
        elif cur[0] == Token.IFENEMY:
            for i in self.__creatures:
                if creature.sees(i) and not i.is_same(creature):
                    creature.set_cursor(int(cur[1]) - 1)
        elif cur[0] == Token.IFRANDOM:
            if random() >= 0.5:
                creature.set_cursor(int(cur[1]) - 1)
        elif cur[0] == Token.GO:
            creature.set_cursor(int(cur[1]) - 1)
        creature.inc_cursor()

    def step(self):
        """Goes through the active creatures in random order and performs their current instruction"""
        shuffle(self.__creatures)
        for creature in self.__creatures:
            self.interpret(creature)