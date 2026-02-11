from core.controller.base_controller import BaseController

class PipelineController(BaseController):
    def __init__(self, world, view, lexer, factory):
        self.world = world
        self.view = view
        self.lexer = lexer
        self.factory = factory

    def lex(self, program_path: str):
        return self.lexer.read_source(program_path)

    def parse(self, tokens):
        return tokens

    def build_commands(self, tokens):
        return self.factory.build(tokens)

    def execute(self, commands, world, view):
        pass

    def run(self, config):
        pass

    def run_steps(self, world, view, steps: int | None = None):
        """
        Shared execution loop
        """
        max_steps = steps if steps is not None else 0
        for i in range(max_steps):
            # keep compatibility with Logo world
            if hasattr(world, "current_cmd_index"):
                world.current_cmd_index = i + 1

            world.step()
            if view:
                view.draw(world)
                view.update()