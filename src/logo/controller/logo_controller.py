from logo.controller.lexer import Lexer
from logo.controller.command_factory import CommandFactory
from core.controller.executor import execute_commands
from core.controller.base_controller import BaseController

class LogoController(BaseController):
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
        execute_commands(commands, world, view)

    def run(self, config):
        for program in config.program_files:
            tokens = self.lex(program)
            parsed = self.parse(tokens)
            commands = self.build_commands(parsed)
            self.execute(commands, self.world, self.view)