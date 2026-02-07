from enum import Enum

class Token(Enum):
    """Tokens representing the vocabulary (excluing numerical arguments) of the Logo language"""
    FORWARD = 0
    BACKWARD = 1
    LEFT = 2
    RIGHT = 3
    PEN_DOWN = 4
    PEN_UP = 5
    SHOW_TURTLE = 6
    HIDE_TURTLE = 7
    HOME = 8
    STAMP = 9
    TELL = 10
    ERROR = 11