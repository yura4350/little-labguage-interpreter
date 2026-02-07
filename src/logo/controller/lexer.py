from .tokens import Token

class Lexer():
    """Reads in and processes Logo source files"""
    def __init__(self):
        pass

    @staticmethod
    def match(lexeme: str) -> Token:
        """Generates a Logo token from the corresponding character sequence"""
        lexeme = lexeme.lower()
        if lexeme == "fd":
            return Token.FORWARD
        if lexeme == "bk":
            return Token.BACKWARD
        if lexeme == "lt":
            return Token.LEFT
        if lexeme == "rt":
            return Token.RIGHT
        if lexeme == "pendown":
            return Token.PEN_DOWN
        if lexeme == "penup":
            return Token.PEN_UP
        if lexeme == "showt":
            return Token.SHOW_TURTLE
        if lexeme == "hidet":
            return Token.HIDE_TURTLE
        if lexeme == "home":
            return Token.HOME
        if lexeme == "stamp":
            return Token.STAMP
        if lexeme == "tell":
            return Token.TELL
        else:
            return Token.ERROR
    
    @staticmethod
    def is_comment(line: str) -> bool:
        """Detects if a line of Logo source code begins with a comment"""
        if not line:
            return False
        return line.lstrip().startswith("#")
    
    @staticmethod
    def string_to_num(string: str) -> int | float:
        """Converts a string to an equivalent number. Must be given an integer or decimal"""
        if "." in string:
            return float(string)
        return int(string)

    @staticmethod
    def read_source(path: str) -> list[tuple[Token, list[float]]]:
        """Reads a Logo source file and returns a list of (Token, args)."""
        commands: list[tuple[Token, list[float]]] = []
        with open(path, "r") as infile:
            for line in infile:
                code_only = line.split("#")[0].strip()
                if not code_only:
                    continue

                lexemes = code_only.split()
                i = 0
                while i < len(lexemes):
                    word = lexemes[i].lower()
                    i += 1

                    token = Lexer.match(word)
                    if token == Token.ERROR:
                        continue

                    # number of args per token
                    if token == Token.TELL:
                        args = []
                        while i < len(lexemes) and lexemes[i].isdigit():
                            args.append(float(lexemes[i]))
                            i += 1
                        commands.append((token, args))
                    elif token in (Token.PEN_DOWN, Token.PEN_UP, Token.SHOW_TURTLE,
                                Token.HIDE_TURTLE, Token.HOME, Token.STAMP):
                        commands.append((token, []))
                    else:
                        # forward/back/left/right expect 1 numeric arg
                        if i < len(lexemes):
                            try:
                                arg = float(lexemes[i])
                                i += 1
                                commands.append((token, [arg]))
                            except ValueError:
                                # bad numeric argument, skip command
                                continue
                        else:
                            # missing argument, skip command
                            continue
        return commands
    
