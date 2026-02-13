from src.karel.controller.lexer import Lexer
from src.karel.controller.tokens import *
from src.core.exceptions.token_exception import TokenError
from pytest import raises


def test_is_comment():
    """Verify that lexer properly detects comments"""
    assert Lexer.is_comment("#.     ")
    assert not Lexer.is_comment("///")
    assert Lexer.is_comment(" # thehishisfihd")

def test_string_to_num():
    """Verify that lexer properly converts strings to numbers"""
    with raises(ValueError):
        Lexer.string_to_num("Hello", 1, "a.txt")
    assert isinstance(Lexer.string_to_num("4", 1, "a.txt"), int)
    assert isinstance(Lexer.string_to_num("4.0", 1, "a.txt"), float)
    assert Lexer.string_to_num("4.0", 1, "a.txt") == 4.0
    assert Lexer.string_to_num("1.0", 1, "a.txt") != 0.999

def test_match():
    """Verity that lexer properly matches character sequences to their corresponding tokens"""
    assert Lexer.match("DEfINE") == DefToken.DEFINE
    assert Lexer.match("FJKDLFSKJ") == DevToken.ERROR
    assert Lexer.match("IF") == FlowToken.IF
    assert Lexer.match("END") == FlowToken.END
    assert Lexer.match("HAve_BeePERs") == KarelTestToken.HAVE_BEEPERS

def test_read_source():
    """Verify that lexer properly reads in darwin source files"""
    tokens = Lexer.read_source("data/testing_input/karel/all.karel")
    assert tokens[0] == (CommandToken.MOVE, 2)
    assert tokens[15] == (3, 17)
    assert tokens[8] == (KarelTestToken.HAVE_BEEPERS, 10)
    assert tokens[20] == ("myCommand", 22)