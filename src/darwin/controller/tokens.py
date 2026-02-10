from enum import Enum

class Token(Enum):
    """Tokens representing the vocabulary (excluing numerical arguments) of the Darwin language"""
    MOVE = 0
    LEFT = 1
    RIGHT = 2
    INFECT = 3
    IFEMPTY = 4
    IFWALL = 5
    IFSAME = 6
    IFENEMY = 7
    IFRANDOM = 8
    GO = 9
    SETSHAPE = 10
    ERROR = 11