from core.controller.base_controller import BaseController
from core.controller.executor import execute_commands
from darwin.controller.lexer import Lexer
from darwin.controller.command_factory import CommandFactory

class DarwinController(BaseController):
    def __init__(self, world, view):
        self.world = world
        self.view = view
        self.lexer = Lexer()
        self.factory = CommandFactory()

    def lex(self, program_path: str):
        return self.lexer.read_source(program_path)

    def parse(self, tokens):
        return tokens

    def build_commands(self, tokens):
        return self.factory.build(tokens)

    def execute(self, world, view, steps=1000):
        # execute_commands(world, view, steps=1000) # Fix the number of steps laterS
        for i in range(steps):
            world.step()
            if view:
                view.draw(world)
                view.update()

    def add_program(self, species, commands, world):
        world.add_program(species, commands)

    def run(self, config):
        for species in config.species:
            print(species)
            tokens = self.lex("data/darwin_species/"+species+".darwin")
            parsed = self.parse(tokens)
            print(parsed)
            commands = self.build_commands(parsed)
            self.add_program(species, commands, self.world)

        self.world.set_creature_program_lengths()
        self.execute(self.world, self.view)