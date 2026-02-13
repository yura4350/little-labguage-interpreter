from enum import Enum, auto

class Token(Enum):
    """Parent class for tokens representing the vocabulary (excluing numerical arguments) of the Karel language"""

class CommandToken(Token):
    """Tokens referring to builtin commands for Karel"""
    MOVE = auto()
    TURN_LEFT = auto()
    PICK_BEEPER = auto()
    PUT_BEEPER = auto()

class KarelTestToken(Token):
    """Tokens referring to builtin commands to ask Karel"""
    FRONT_BLOCKED = auto()
    FRONT_CLEAR = auto()
    ON_BEEPER = auto()
    NOT_ON_BEEPER = auto()
    HAVE_BEEPERS = auto()
    HAVE_NO_BEEPERS = auto()

class FlowToken(Token):
    """Tokens supporting control flow statments"""
    IF = auto()
    THEN = auto()
    ELSE = auto()
    END = auto()
    ITERATE = auto()
    TIMES = auto()
    WHILE = auto()
    DO = auto()

class DefToken(Token):
    """Tokens used to define new commands"""
    DEFINE = auto()
    AS = auto()

class DevToken(Token):
    """Tokens used to handle the lexing and parsing of Karel source files"""
    ERROR = auto()
    CUSTOM_CALL = auto()
