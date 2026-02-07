from .tokens import Token
from .logo_commands import (
    ForwardCommand, BackwardCommand, LeftTurnCommand, RightTurnCommand,
    PenDownCommand, PenUpCommand, ShowTurtleCommand, HideTurtleCommand,
    HomeCommand, StampCommand, TellCommand
)

class CommandFactory:
    def __init__(self):
        self.command_map = {
            Token.FORWARD: (ForwardCommand, 1),
            Token.BACKWARD: (BackwardCommand, 1),
            Token.LEFT: (LeftTurnCommand, 1),
            Token.RIGHT: (RightTurnCommand, 1),
            Token.PEN_DOWN: (PenDownCommand, 0),
            Token.PEN_UP: (PenUpCommand, 0),
            Token.SHOW_TURTLE: (ShowTurtleCommand, 0),
            Token.HIDE_TURTLE: (HideTurtleCommand, 0),
            Token.HOME: (HomeCommand, 0),
            Token.STAMP: (StampCommand, 0),
            Token.TELL: (TellCommand, "GREEDY"),
        }

    def build(self, token_stream):
        """
        token_stream: list of (Token, list[float])
        returns: list[Command]
        """
        commands = []
        for token, args in token_stream:
            if token not in self.command_map:
                continue

            cmd_type, num_args = self.command_map[token]

            if num_args == "GREEDY":
                # args already a list of numbers for TELL
                commands.append(cmd_type(args))
            else:
                if len(args) == num_args:
                    commands.append(cmd_type(*args))
                # else: skip or log error
        return commands