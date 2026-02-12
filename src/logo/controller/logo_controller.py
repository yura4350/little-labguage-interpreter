from src.core.controller.pipeline_controller import PipelineController
from src.logo.controller.lexer import Lexer
from src.logo.controller.command_factory import CommandFactory

class LogoController(PipelineController):
    def __init__(self, world, view, language_code: str = "en"):
        super().__init__(world, view, Lexer(language_code), CommandFactory())

    def execute(self, commands, world, view):
        world.current_program = commands
        world.current_cmd_index = 0

        for tid in world.active_turtle_ids:
            world.set_program(tid, commands)

        # Initial sync so first movement draws from configured home
        if view:
            view.draw(world)
            view.update()

        self.run_steps(world, view, steps=len(commands))

    def run(self, config):
        for program in config.program_files:
            tokens = self.lex(program)
            parsed = self.parse(tokens)
            commands = self.build_commands(parsed)
            self.execute(commands, self.world, self.view)