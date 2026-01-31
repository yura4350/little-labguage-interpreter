from src.darwin.controller.lexer import Lexer
from src.darwin.controller.darwin_tokens import Token

def test_is_comment():
    assert Lexer.is_comment("#.     ")
    assert not Lexer.is_comment("///")
    assert not Lexer.is_comment(" # thehishisfihd")

def test_match():
    assert Lexer.match("go") == Token.GO
    assert Lexer.match("gO") == Token.GO
    assert Lexer.match("THIS IS A TOKEN LOL") == Token.ERROR
    assert Lexer.match("LEFT TOKEN") == Token.ERROR
    assert Lexer.match("LEFT") == Token.LEFT

def test_string_to_num():
    assert isinstance(Lexer.string_to_num("4"), int)
    assert isinstance(Lexer.string_to_num("4.0"), float)
    assert Lexer.string_to_num("4.0") == 4.0
    assert Lexer.string_to_num("1.0") != 0.999

def test_read_source():
    marcher = "marcher.darwin"
    complete = "complete.darwin"
    assert Lexer.read_source(f"data/darwin_species/{marcher}")[1] == (Token.MOVE, 10)
    assert Lexer.read_source(f"tdata/darwin_species/{marcher}")[2] == (Token.GO, 1)
    assert len(Lexer.read_source(f"data/darwin_species/{marcher}")) == 2
    assert len(Lexer.read_source(f"data/darwin_species/{complete}")) == 10
    assert Lexer.read_source(f"data/darwin_species/{complete}")[4] == (Token.INFECT, 0)