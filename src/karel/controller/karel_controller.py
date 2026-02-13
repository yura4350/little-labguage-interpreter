from src.core.controller.pipeline_controller import PipelineController
from src.karel.controller.lexer import Lexer
from src.karel.controller.command_factory import CommandFactory
from src.core.exceptions.config_exception import ConfigError


class KarelController(PipelineController):
    def __init__(self, world, view):
        super().__init__(world, view, Lexer(), CommandFactory())

    def execute(self, commands, world, view):
        self.run_steps(world, view, steps=1000)

    def add_program(self, name, commands, world):
        world.add_command(name, commands)

    def run(self, config):
        if len(config.program_files) != 1:
            raise ConfigError("Error: One program file must be specified to run a Karel simulation.")
        program = config.program_files[0]
        tokens = self.lex(program)
        commands = self.build_commands(tokens)
        self.world.set_main(commands)
        self.execute(commands, self.world, self.view)