from .tokens import Token

# Make a folder in core to store custom exceptions
class TokenError(Exception):
    def __init__(self, message):
        super().__init__("\n\n\t" + message + "\n")

class Lexer():
    """Reads in and processes Darwin source files"""
    def __init__(self):
        pass

    @staticmethod
    def match(lexeme: str) -> Token:
        """Generates a Darwin token from the corresponding character sequence"""
        lexeme = lexeme.lower()
        if lexeme == "move":
            return Token.MOVE
        if lexeme == "left":
            return Token.LEFT
        if lexeme == "right":
            return Token.RIGHT
        if lexeme == "infect":
            return Token.INFECT
        if lexeme == "ifempty":
            return Token.IFEMPTY
        if lexeme == "ifwall":
            return Token.IFWALL
        if lexeme == "ifsame":
            return Token.IFSAME
        if lexeme == "ifenemy":
            return Token.IFENEMY
        if lexeme == "ifrandom":
            return Token.IFRANDOM
        if lexeme == "go":
            return Token.GO
        if lexeme == "setshape":
            return Token.SETSHAPE
        else:
            return Token.ERROR

    @staticmethod
    def string_to_num(string: str) -> int | float:
        """Converts a string to an equivalent number. Must be given an integer or decimal"""
        if "." in string:
            return float(string)
        return int(string)

    @staticmethod
    def is_comment(line: str) -> bool:
        """Detects if a line of Darwin source code begins with a comment"""
        if not line:
            return False
        return line.lstrip().startswith("#")

    @staticmethod
    def read_source(path: str) -> dict[int, tuple[Token, int | float]]:
        """Reads a Darwin sourcefile and processes the commands into tokens and numerical arguments"""
        commands: dict[int, tuple[Token, int | float]] = {}
        inc: int = 1
        with open(path, "r") as infile:
            for line in infile:
                if Lexer.is_comment(line):
                    continue
                lexemes = line.split()
                if len(lexemes) > 2:
                    raise TokenError(f"Error: Illegal number of symbols on line {inc} in file: '{path}'. Lines should contain one command followed by an optional argument.")
                if len(lexemes) < 1:
                    continue
                command = Lexer.match(lexemes[0])
                if command == Token.ERROR:
                    raise TokenError(f"Error: Unrecognized command on line {inc} in file: '{path}'.")
                if command == Token.INFECT:
                    arg = 0
                else:
                    arg = Lexer.string_to_num(lexemes[1])
                commands[inc] = (command, arg)
                inc += 1
        return commands