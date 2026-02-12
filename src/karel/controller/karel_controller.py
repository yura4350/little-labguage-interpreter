from core.controller.pipeline_controller import PipelineController
from karel.controller.lexer import Lexer
from karel.controller.command_factory import CommandFactory


class DarwinController(PipelineController):
    def __init__(self, world, view):
        super().__init__(world, view, Lexer(), CommandFactory())

    def execute(self, commands, world, view):
        steps = 1000
        self.run_steps(world, view, steps=steps)

    def add_program(self, name, commands, world):
        world.add_program(name, commands)

    def run(self, config):
        raise NotImplementedError