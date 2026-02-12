from abc import ABC, abstractmethod
from src.core.config.schema import AppConfig


class BaseController(ABC):
    @abstractmethod
    def lex(self, program_text: str):
        """Lex the program text into tokens"""
        raise NotImplementedError()

    @abstractmethod
    def parse(self, tokens):
        """Parse the tokens into an AST"""
        raise NotImplementedError()

    @abstractmethod
    def build_commands(self, ast_or_tokens):
        """Build the commands from the AST or tokens"""
        raise NotImplementedError()

    @abstractmethod
    def execute(self, commands, world, view):
        """Execute the commands"""
        raise NotImplementedError()

    @abstractmethod
    def run(self, config: AppConfig):
        """Run the controller"""
        raise NotImplementedError()