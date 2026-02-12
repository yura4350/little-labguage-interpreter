from src.core.controller.pipeline_controller import PipelineController
from src.darwin.controller.lexer import Lexer
from src.darwin.controller.command_factory import CommandFactory


class DarwinController(PipelineController):
    def __init__(self, world, view, language_code: str = "en"):
        super().__init__(world, view, Lexer(language_code), CommandFactory())

    def execute(self, commands, world, view):
        steps = 1000
        self.run_steps(world, view, steps=steps)

    def add_program(self, species, commands, world):
        world.add_program(species, commands)

    def add_species(self, species, commands, world):
        self.add_program(species, commands, world)
        world.add_color(species)

    def run(self, config):
        for species in config.species:
            tokens = self.lex(config.species_path + species + ".txt")
            parsed = self.parse(tokens)
            commands = self.build_commands(parsed)
            self.add_species(species, commands, self.world)

        self.world.set_creature_program_lengths()
        self.world.set_creature_colors()
        self.execute([], self.world, self.view)