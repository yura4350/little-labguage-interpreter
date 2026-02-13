from .tokens import Token, CommandToken, TestToken, FlowToken, DefToken, DevToken
from core.exceptions.token_exception import TokenError

class Lexer():
    """Reads in and processes Darwin source files"""
    def __init__(self):
        pass

    @staticmethod
    def match(lexeme: str) -> Token:
        """Generates a Darwin token from the corresponding character sequence"""
        lexeme = lexeme.lower()
        if lexeme == "move":
            return CommandToken.MOVE
        if lexeme == "turn_left":
            return CommandToken.TURN_LEFT
        if lexeme == "pick_beeper":
            return CommandToken.PICK_BEEPER
        if lexeme == "put_beeper":
            return CommandToken.PUT_BEEPER
        if lexeme == "front_blocked":
            return TestToken.FRONT_BLOCKED
        if lexeme == "front_clear":
            return TestToken.FRONT_CLEAR
        if lexeme == "on_beeper":
            return TestToken.ON_BEEPER
        if lexeme == "not_on_beeper":
            return TestToken.NOT_ON_BEEPER
        if lexeme == "have_beepers":
            return TestToken.HAVE_BEEPERS
        if lexeme == "have_no_beepers":
            return TestToken.HAVE_NO_BEEPERS
        if lexeme == "if":
            return FlowToken.IF
        if lexeme == "then":
            return FlowToken.THEN
        if lexeme == "else":
            return FlowToken.ELSE
        if lexeme == "end":
            return FlowToken.END
        if lexeme == "iterate":
            return FlowToken.ITERATE
        if lexeme == "times":
            return FlowToken.TIMES
        if lexeme == "while":
            return FlowToken.WHILE
        if lexeme == "do":
            return FlowToken.DO
        if lexeme == "define":
            return DefToken.DEFINE
        if lexeme == "as":
            return DefToken.AS
        else:
            return DevToken.ERROR

    @staticmethod
    def string_to_num(string: str, linenum: int, filename: str) -> int | float:
        """Converts a string to an equivalent number. Must be given an integer or decimal"""
        try:
            f = float(string)
            i = int(string)
        except:
            raise ValueError(f"Error: Expected a number on line {linenum} in file: '{filename}'. Got {string} instead.")
        if "." in string:
            return f
        return i

    @staticmethod
    def is_comment(line: str) -> bool:
        """Detects if a line of Darwin source code begins with a comment"""
        if not line:
            return False
        return line.lstrip().startswith("#")
    
    def _valid_name(name: str, linenum: int, filename: str) -> bool:
        if len(name) == 0:
            raise ValueError(f"Error: Expected a name on line {linenum} in file: '{filename}', but got nothing instead.")
        if not (name[0].isalpha() or name[0] == '_'):
            raise ValueError(f"Error: Command name on line {linenum} in file '{filename}' begins with illegal character: '{name[0]}'. Names must begin with a letter or underscore.")

    @staticmethod
    def read_source(path: str) -> list:
        """Reads a Darwin sourcefile and processes the commands into tokens and numerical arguments"""
        tokens: list[tuple[Token | int | str, int]] = []
        nameset: set[str] = set()
        linenum: int = 1

        num: bool = False
        name: bool = False
        with open(path, "r") as infile:
            for line in infile:
                if Lexer.is_comment(line):
                    continue
                lexemes = line.split()
                if len(lexemes) < 1:
                    continue
                for lexeme in lexemes:
                    if num:
                        token = Lexer.string_to_num(lexeme)
                        if (isinstance(token, float)):
                            raise TokenError(f"Error: Expecting whole number on line {linenum} in file: '{path}'. Got {token} instead.")
                        tokens.append((token, linenum))
                        num = False
                        inc += 1
                        continue
                    elif name:
                        if Lexer._valid_name(lexeme):
                            tokens.append((lexeme, linenum))
                            nameset.add(lexeme)
                            name = False
                            inc += 1
                            continue
                    if lexeme in nameset:
                        token = lexeme
                    else:
                        token = Lexer.match(lexeme)
                    if token == Token.ERROR:
                        raise TokenError(f"Error: Unrecognized token {lexeme} on line {linenum} in file: '{path}'.")
                    elif token == FlowToken.ITERATE:
                        num = True
                    elif token == DefToken.DEFINE:
                        name = True
                    tokens.append((token, linenum))
                inc += 1
        return tokens