from .tokens import Token
from src.core.internationalization.command_language import build_lexeme_to_token

class Lexer():
    """Reads in and processes Logo source files"""

    def __init__(self, language_code: str = "en"):
        canonical_to_token = {
            "forward": Token.FORWARD,
            "backward": Token.BACKWARD,
            "left": Token.LEFT,
            "right": Token.RIGHT,
            "pendown": Token.PEN_DOWN,
            "penup": Token.PEN_UP,
            "showturtle": Token.SHOW_TURTLE,
            "hideturtle": Token.HIDE_TURTLE,
            "home": Token.HOME,
            "stamp": Token.STAMP,
            "tell": Token.TELL,
        }

        # Fallbacks
        legacy_fallbacks = {
            "fd": Token.FORWARD,
            "bk": Token.BACKWARD,
            "lt": Token.LEFT,
            "rt": Token.RIGHT,
            "pendown": Token.PEN_DOWN,
            "penup": Token.PEN_UP,
            "showt": Token.SHOW_TURTLE,
            "hidet": Token.HIDE_TURTLE,
            "home": Token.HOME,
            "stamp": Token.STAMP,
            "tell": Token.TELL,
        }

        self.lexeme_to_token = build_lexeme_to_token(
            app="logo",
            language_code=language_code,
            canonical_to_token=canonical_to_token,
            fallback_lexemes=legacy_fallbacks,
        )

    def match(self, lexeme: str) -> Token:
        return self.lexeme_to_token.get(lexeme.lower(), Token.ERROR)
    
    @staticmethod
    def is_comment(line: str) -> bool:
        """Detects if a line of Logo source code begins with a comment"""
        if not line:
            return False
        return line.lstrip().startswith("#")
    
    @staticmethod
    def _try_float(string: str):
        try:
            return float(string)
        except ValueError:
            return None

    def read_source(self, path: str) -> list[tuple[Token, list[float]]]:
        """Reads a Logo source file and returns a list of (Token, args)."""
        commands: list[tuple[Token, list[float]]] = []

        with open(path, "r", encoding="utf-8") as infile:
            for line in infile:
                code_only = line.split("#")[0].strip()
                if not code_only:
                    continue

                lexemes = code_only.split()
                i = 0
                while i < len(lexemes):
                    token = self.match(lexemes[i])
                    i += 1

                    if token == Token.ERROR:
                        continue

                    # number of args per token
                    if token == Token.TELL:
                        args = []
                        while i < len(lexemes):
                            n = self._try_float(lexemes[i])
                            if n is None:
                                break
                            args.append(float(lexemes[i]))
                            i += 1
                        commands.append((token, args))
                    elif token in (Token.PEN_DOWN, Token.PEN_UP, Token.SHOW_TURTLE,
                                Token.HIDE_TURTLE, Token.HOME, Token.STAMP):
                        commands.append((token, []))
                    else:
                        if i >= len(lexemes):
                            continue
                        arg = self._try_float(lexemes[i])
                        if arg is None:
                            continue
                        i += 1
                        commands.append((token, [arg]))
        return commands
    
