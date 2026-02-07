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

    def execute(self, commands, world, view):
        world.set_program(commands)
        execute_commands(world, view, steps=1000) # Fix the number of steps laterS

    def run(self, config):
        for program in config.program_files:
            tokens = self.lex(program)
            parsed = self.parse(tokens)
            commands = self.build_commands(parsed)
            self.execute(commands, self.world, self.view)