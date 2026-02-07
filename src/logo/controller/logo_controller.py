from core.controller.base_controller import BaseController
from core.model.world_base import WorldBase
from core.view.view_base import ViewBase
from core.config.schema import AppConfig

class LogoController(BaseController):
    def __init__(self, world: WorldBase, view: ViewBase):
        self.world = world
        self.view = view

    def lex(self, program_text: str):
        """Lex the program text into tokens"""
        pass

    def parse(self, tokens):
        """Parse the tokens into an AST"""
        pass
    
    def build_commands(self, ast_or_tokens):
        """Build the commands from the AST or tokens"""
        pass

    def execute(self, commands, world, view):
        """Execute the commands"""
        pass

    def run(self, config: AppConfig):
        """Run the controller"""
        pass