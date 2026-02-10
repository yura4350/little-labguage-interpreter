from .command import Command
from random import random

class MoveCommand(Command):
    def __init__(self, value):
        super().__init__()
        self.value = value
    def execute(self, creature, world=None):
        creature.move(self.value)
        return False

class LeftCommand(Command):
    def __init__(self, value):
        super().__init__()
        self.value = value
    def execute(self, creature, world=None):
        creature.rotate(self.value)
        return False

class RightCommand(Command):
    def __init__(self, value):
        super().__init__()
        self.value = -value
    def execute(self, creature, world=None):
        creature.rotate(self.value)
        return False

class InfectCommand(Command):
    def __init__(self):
        super().__init__()
        self.requires_world = True
    def execute(self, creature, world=None):
        target = world.first_visible(creature)
        if target:
            creature.infect(target)
        return False

class IfEmptyCommand(Command):
    def __init__(self, target):
        super().__init__()
        self.target = target
        self.requires_world = True
    def execute(self, creature, world=None):
        if world.is_empty_ahead(creature):
            creature.set_cursor(self.target)
            return True
        return False

class IfWallCommand(Command):
    def __init__(self, target):
        super().__init__()
        self.target = target
        self.requires_world = True
    def execute(self, creature, world=None):
        if creature.sees_wall(world.get_width(), world.get_height()):
            creature.set_cursor(self.target)
            return True
        return False

class IfSameCommand(Command):
    def __init__(self, target):
        super().__init__()
        self.target = target
        self.requires_world = True
    def execute(self, creature, world=None):
        if world.is_same_ahead(creature):
            creature.set_cursor(self.target)
            return True
        return False

class IfEnemyCommand(Command):
    def __init__(self, target):
        super().__init__()
        self.target = target
        self.requires_world = True
    def execute(self, creature, world=None):
        if world.is_enemy_ahead(creature):
            creature.set_cursor(self.target)
            return True
        return False

class IfRandomCommand(Command):
    def __init__(self, target):
        super().__init__()
        self.target = target
    def execute(self, creature, world=None):
        if random() >= 0.5:
            creature.set_cursor(self.target)
            return True
        return False

class GoCommand(Command):
    def __init__(self, target):
        super().__init__()
        self.target = target
    def execute(self, creature, world=None):
        creature.set_cursor(self.target)
        return True
    
class SetShapeCommand(Command):
    def __init__(self, shape):
        super().__init__()
        self.shape = shape
    def execute(self, creature, world=None):
        creature.set_shape(self.shape)
        return True