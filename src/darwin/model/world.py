from src.core.model.world_base import WorldBase
from random import shuffle

class DarwinWorld(WorldBase):
    def __init__(self, width=800, height=800):
        self.creatures = []
        self.colors = {}
        self.commands = {}
        self.width = width
        self.height = height
        self.__color_seed = 200 # 8-bit number

    def add_entity(self, entity):
        self.creatures.append(entity)

    def set_creatures(self, creatures):
        self.creatures = creatures

    def set_creature_program_lengths(self):
        if not self.commands:
            raise NotImplementedError
        for creature in self.creatures:
            creature.set_num_commands(len(self.commands[creature.get_species()]))

    def set_creature_colors(self):
        if not self.creatures:
            raise NotImplementedError
        for creature in self.creatures:
            creature.set_color(self.colors[creature.get_species()])

    def add_color(self, species):
        self.colors[species] = self.__random_color()

    def get_creatures(self):
        return list(self.creatures)

    def add_program(self, species, commands):
        self.commands[species] = commands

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
            cmd = self.commands[creature.get_species()][creature.get_cursor() - 1]
            cmd.execute(creature, self)
            creature.inc_cursor()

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