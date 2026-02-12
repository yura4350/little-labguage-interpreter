from .tokens import Token
from src.core.exceptions.token_exception import TokenError
from src.core.internationalization.command_language import build_lexeme_to_token


class Lexer:
    """Reads and processes Darwin source files."""

    def __init__(self, language_code: str = "en"):
        canonical_to_token = {
            "move": Token.MOVE,
            "left": Token.LEFT,
            "right": Token.RIGHT,
            "infect": Token.INFECT,
            "ifempty": Token.IFEMPTY,
            "ifwall": Token.IFWALL,
            "ifsame": Token.IFSAME,
            "ifenemy": Token.IFENEMY,
            "ifrandom": Token.IFRANDOM,
            "go": Token.GO,
            "setshape": Token.SETSHAPE,
        }

        self.lexeme_to_token = build_lexeme_to_token(
            app="darwin",
            language_code=language_code,
            canonical_to_token=canonical_to_token,
            fallback_lexemes=None,
        )

    def match(self, lexeme: str) -> Token:
        return self.lexeme_to_token.get(lexeme.lower(), Token.ERROR)

    @staticmethod
    def string_to_num(string: str) -> int | float:
        if "." in string:
            return float(string)
        return int(string)

    @staticmethod
    def is_comment(line: str) -> bool:
        if not line:
            return False
        return line.lstrip().startswith("#")

    def read_source(self, path: str) -> dict[int, tuple[Token, int | float]]:
        commands = {}
        inc = 1

        with open(path, "r", encoding="utf-8") as infile:
            for line in infile:
                if self.is_comment(line):
                    continue

                lexemes = line.split()
                if len(lexemes) == 0:
                    continue
                if len(lexemes) > 2:
                    raise TokenError(
                        f"Error: Illegal number of symbols on line {inc} in file: '{path}'. "
                        "Lines should contain one command followed by an optional argument."
                    )

                command = self.match(lexemes[0])
                if command == Token.ERROR:
                    raise TokenError(
                        f"Error: Unrecognized command on line {inc} in file: '{path}'."
                    )

                if command == Token.INFECT:
                    arg = 0.0
                else:
                    if len(lexemes) < 2:
                        raise TokenError(
                            f"Error: Missing argument on line {inc} in file: '{path}'."
                        )
                    arg = self.string_to_num(lexemes[1])

                commands[inc] = (command, arg)
                inc += 1

        return commands