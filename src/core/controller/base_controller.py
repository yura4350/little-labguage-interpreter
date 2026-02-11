from abc import ABC, abstractmethod
from core.config.schema import AppConfig


class BaseController(ABC):
    @abstractmethod
    def lex(self, program_text: str):
        """Lex the program text into tokens"""
        pass

    @abstractmethod
    def parse(self, tokens):
        """Parse the tokens into an AST"""
        pass

    @abstractmethod
    def build_commands(self, ast_or_tokens):
        """Build the commands from the AST or tokens"""
        pass

    @abstractmethod
    def execute(self, commands, world, view):
        """Execute the commands"""
        pass

    @abstractmethod
    def run(self, config: AppConfig):
        """Run the controller"""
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