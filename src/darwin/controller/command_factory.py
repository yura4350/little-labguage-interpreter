from .tokens import Token
from .darwin_commands import (
    MoveCommand, LeftCommand, RightCommand, InfectCommand,
    IfEmptyCommand, IfWallCommand, IfSameCommand, IfEnemyCommand,
    IfRandomCommand, GoCommand, SetShapeCommand
)

class CommandFactory:
    def __init__(self):
        self.command_map = {
            Token.MOVE: (MoveCommand, 1),
            Token.LEFT: (LeftCommand, 1),
            Token.RIGHT: (RightCommand, 1),
            Token.INFECT: (InfectCommand, 0),
            Token.IFEMPTY: (IfEmptyCommand, 1),
            Token.IFWALL: (IfWallCommand, 1),
            Token.IFSAME: (IfSameCommand, 1),
            Token.IFENEMY: (IfEnemyCommand, 1),
            Token.IFRANDOM: (IfRandomCommand, 1),
            Token.GO: (GoCommand, 1),
            Token.SETSHAPE: (SetShapeCommand, 1)
        }

    def build(self, token_map: dict[int, tuple[Token, int | float]]):
        commands = []
        for _, (token, arg) in token_map.items():
            cls, num_args = self.command_map[token]
            if num_args == 0:
                commands.append(cls())
            else:
                commands.append(cls(arg))
        return commands