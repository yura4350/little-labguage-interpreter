from core.model.world_base import WorldBase
from random import shuffle

class World(WorldBase):
    def __init__(self, width=800, height=800):
        self.creatures = []
        self.commands = []
        self.width = width
        self.height = height

    def add_entity(self, entity):
        self.creatures.append(entity)

    def set_creatures(self, creatures):
        self.creatures = creatures

    def get_creatures(self):
        return list(self.creatures)

    def set_program(self, commands):
        self.commands = commands
        for creature in self.creatures:
            creature.set_cursor(1)

    def get_width(self):
        return self.width

    def get_height(self):
        return self.height

    def first_visible(self, creature):
        for other in self.creatures:
            if other is creature:
                continue
            if creature.sees(other):
                return other
        return None

    def is_empty_ahead(self, creature):
        return self.first_visible(creature) is None

    def is_same_ahead(self, creature):
        other = self.first_visible(creature)
        return other is not None and other.is_same(creature)

    def is_enemy_ahead(self, creature):
        other = self.first_visible(creature)
        return other is not None and not other.is_same(creature)

    def step(self):
        if not self.commands:
            return
        shuffle(self.creatures)
        for creature in self.creatures:
            cmd = self.commands[creature.get_cursor() - 1]
            jumped = cmd.execute(creature, self)
            if not jumped:
                creature.inc_cursor()