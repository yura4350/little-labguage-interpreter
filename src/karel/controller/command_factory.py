from .tokens import CommandToken, KarelTestToken, FlowToken, DefToken, Token
from .karel_commands import (
    MoveCommand, LeftCommand, PickBeeperCommand, PutBeeperCommand, IfCommand, IterateCommand, WhileCommand, DefineCommand, CallCommand
)
from src.core.exceptions.token_exception import TokenError

class CommandFactory:
    """Produces a sequence of commands from a stream of tokens"""
    def __init__(self):
        self.tokens = None
        self.cursor = 0
        self.len = 0
        self.nameset = set()
        self.token_map = {
            CommandToken.MOVE: self.__MoveCommand,
            CommandToken.TURN_LEFT: self.__LeftCommand,
            CommandToken.PICK_BEEPER: self.__PickBeeperCommand,
            CommandToken.PUT_BEEPER: self.__PutBeeperCommand,
            FlowToken.IF: self.__IfCommand,
            FlowToken.ITERATE: self.__IterateCommand,
            FlowToken.WHILE: self.__WhileCommand,
            DefToken.DEFINE: self.__DefineCommand
        }

    def __MoveCommand(self, MOVE):
        return MoveCommand()
    
    def __LeftCommand(self, LEFT):
        return LeftCommand()
    
    def __PickBeeperCommand(self, PICK_BEEPER):
        return PickBeeperCommand()
    
    def __PutBeeperCommand(self, PUT_BEEPER):
        return PutBeeperCommand()

    # IF = IF token, cursor currently at test
    def __IfCommand(self, IF):
        """Parses an if command"""
        # test
        cur = self.__cur()
        if not cur:
            raise TokenError(f"Error: Unclosed IF statment on line {IF[1]}. IF blocks must be terminated with an END statment.")
        next, next_ln = cur
        if not isinstance(next, KarelTestToken):
            raise TokenError(f"Error: Invalid test on line {next_ln}. IF statments must be followed by a Karel test.")
        test = self.__consume()
        # THEN
        cur = self.__cur()
        if not cur:
            raise TokenError(f"Error: Unclosed IF statment on line {IF[1]}. IF blocks must be terminated with an END statment.")
        next, next_ln = cur
        if not (next is FlowToken.THEN):
            raise TokenError(f"Error: Unreckognized token {next} on line {next_ln}. Usage: IF test THEN instruction(s) ELSE instructions(s) END.")
        self.__consume()
        # trueExps
        if self.__at_end():
            raise TokenError(f"Error: Unclosed IF statment on line {IF[1]}. IF blocks must be terminated with an END statment.")
        trueExps = []
        while not (self.__cur()[0] is FlowToken.ELSE or self.__cur()[0] is FlowToken.END):
            cur = self.__consume()
            try:
                f = self.token_map[cur[0]]
            except KeyError:
                raise TokenError(f"Error: Unexpected Token {cur[0]} on line {cur[1]}.")
            trueExps.append(f(cur))
            if self.__at_end():
                raise TokenError(f"Error: Unclosed IF statment on line {IF[1]}. IF blocks must be terminated with an END statment.")
        # ELSE or END
        if not (self.__consume() is FlowToken.END):
            return IfCommand(test, trueExps)
        # falseExps
        if self.__at_end():
            raise TokenError(f"Error: Unclosed IF statment on line {IF[1]}. IF blocks must be terminated with an END statment.")
        falseExps = []
        while not (self.__cur()[0] is FlowToken.END):
            cur = self.__consume()
            try:
                f = self.token_map[cur[0]]
            except KeyError:
                raise TokenError(f"Error: Unexpected Token {cur[0]} on line {cur[1]}.")
            falseExps.append(f(cur))
            if self.__at_end():
                raise TokenError(f"Error: Unclosed IF statment on line {IF[1]}. IF blocks must be terminated with an END statment.")
        # END
        self.__consume()
        return IfCommand(test, trueExps, falseExps)
    
    def __WhileCommand(self, WHILE):
        """Parses a while command"""
        # test
        cur = self.__cur()
        if not cur:
            raise TokenError(f"Error: Unclosed WHILE statment on line {WHILE[1]}. WHILE blocks must be terminated with an END statment.")
        next, next_ln = cur
        if not isinstance(next, KarelTestToken):
            raise TokenError(f"Error: Invalid test on line {next_ln}. WHILE statments must be followed by a Karel test.")
        test = self.__consume()
        # DO
        cur = self.__cur()
        if not cur:
            raise TokenError(f"Error: Unclosed WHILE statment on line {WHILE[1]}. WHILE blocks must be terminated with an END statment.")
        next, next_ln = cur
        if not (next is FlowToken.DO):
            raise TokenError(f"Error: Unreckognized token on line {next_ln}. Usage: WHILE test DO instruction(s) END.")
        self.__consume()
        # instructions
        if self.__at_end():
            raise TokenError(f"Error: Unclosed WHILE statment on line {WHILE[1]}. WHILE blocks must be terminated with an END statment.")
        instructions = []
        while not (self.__cur()[0] is FlowToken.END):
            cur = self.__consume()
            try:
                f = self.token_map[cur[0]]
            except KeyError:
                raise TokenError(f"Error: Unexpected Token {cur[0]} on line {cur[1]}.")
            instructions.append(f(cur))
            if self.__at_end():
                raise TokenError(f"Error: Unclosed WHILE statment on line {WHILE[1]}. WHILE blocks must be terminated with an END statment.")
        # END
        self.__consume()
        return WhileCommand(test, instructions)

    def __IterateCommand(self, ITERATE):
        """Parses an iterate command"""
        # num
        cur = self.__cur()
        if not cur:
            raise TokenError(f"Error: Unclosed ITERATE statment on line {ITERATE[1]}. ITERATE blocks must be terminated with an END statment.")
        next, next_ln = cur
        if not isinstance(next, int):
            raise TokenError(f"Error: Invalid num on line {next_ln}. ITERATE statments must be followed by an integer.")
        num = self.__consume()
        # TIMES
        cur = self.__cur()
        if not cur:
            raise TokenError(f"Error: Unclosed ITERATE statment on line {ITERATE[1]}. ITERATE blocks must be terminated with an END statment.")
        next, next_ln = cur
        if not (next is FlowToken.TIMES):
            raise TokenError(f"Error: Unreckognized token on line {next_ln}. Usage: WHILE test DO instruction(s) END.")
        self.__consume()
        # instructions
        if self.__at_end():
            raise TokenError(f"Error: Unclosed ITERATE statment on line {ITERATE[1]}. ITERATE blocks must be terminated with an END statment.")
        instructions = []
        while not (self.__cur()[0] is FlowToken.END):
            cur = self.__consume()
            try:
                f = self.token_map[cur[0]]
            except KeyError:
                raise TokenError(f"Error: Unexpected Token {cur[0]} on line {cur[1]}.")
            instructions.append(f(cur))
            if self.__at_end():
                raise TokenError(f"Error: Unclosed ITERATE statment on line {ITERATE[1]}. ITERATE blocks must be terminated with an END statment.")
        # END
        self.__consume()
        return IterateCommand(num[0], instructions)
    
    def __DefineCommand(self, DEFINE):
        """Parses a user-defined command"""
        # name
        cur = self.__cur()
        if not cur:
            raise TokenError(f"Error: Unclosed DEFINE statment on line {DEFINE[1]}. DEFINE blocks must be terminated with an END statment.")
        next, next_ln = cur
        if not isinstance(next, str):
            raise TokenError(f"Error: Invalid name on line {next_ln}. DEFINE statments must be followed by an name that should not be an existing command.")
        name = self.__consume()
        if name in self.nameset:
            raise TokenError(f"Error: Invalid name on line {next_ln}. Name is already associated with a previous definition.")
        self.nameset.add(name)
        # AS
        cur = self.__cur()
        if not cur:
            raise TokenError(f"Error: Unclosed DEFINE statment on line {DEFINE[1]}. DEFINE blocks must be terminated with an END statment.")
        next, next_ln = cur
        if not (next is DefToken.AS):
            raise TokenError(f"Error: Unreckognized token on line {next_ln}. Usage: DEFINE name AS instruction(s) END.")
        self.__consume()
        # instructions
        if self.__at_end():
            raise TokenError(f"Error: Unclosed DEFINE statment on line {DEFINE[1]}. DEFINE blocks must be terminated with an END statment.")
        instructions = []
        while not (self.__cur()[0] is FlowToken.END):
            cur = self.__consume()
            try:
                f = self.token_map[cur[0]]
            except KeyError:
                raise TokenError(f"Error: Unexpected Token {cur[0]} on line {cur[1]}.")
            instructions.append(f(cur))
            if self.__at_end():
                raise TokenError(f"Error: Unclosed DEFINE statment on line {DEFINE[1]}. DEFINE blocks must be terminated with an END statment.")
        # END
        self.__consume()
        return DefineCommand(name, instructions)
    
    def __CallCommand(self, name):
        return CallCommand(name)

    def __load_tokens(self, tokens):
        self.tokens = tokens
        self.len = len(tokens)

    def __at_end(self):
        return self.cursor >= self.len

    def __consume(self):
        out = self.tokens[self.cursor]
        self.cursor += 1
        return out
    
    def __peek(self):
        if self.cursor >= self.len-1:
            return None
        return self.tokens[self.cursor+1]
    
    def __cur(self):
        if self.__at_end():
            return None
        return self.tokens[self.cursor]
    
    def parse(self):
        commands = []
        while not self.__at_end():
            cur = self.__consume()
            if cur[0] in self.nameset:
                f = self.__CallCommand
            else:
                try:
                    f = self.token_map[cur[0]]
                except KeyError:
                    raise TokenError(f"Error: Unexpected Token {cur[0]} on line {cur[1]}.")
            commands.append(f(cur))
        return commands
    
    def build(self, tokens: list):
        self.__load_tokens(tokens)
        commands = self.parse()
        return commands
