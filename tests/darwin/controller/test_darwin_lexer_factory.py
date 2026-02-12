import pytest

from src.darwin.controller.lexer import Lexer
from src.darwin.controller.tokens import Token
from src.core.exceptions.token_exception import TokenError
from src.darwin.controller.command_factory import CommandFactory
from src.darwin.controller.darwin_commands import MoveCommand, InfectCommand, SetShapeCommand


def test_lexer_read_source_parses_valid_commands(tmp_path):
    p = tmp_path / "prog.txt"
    p.write_text(
        "# comment\n"
        "move 10\n"
        "left 90\n"
        "infect\n"
    )

    lexer = Lexer(language_code="en")
    out = lexer.read_source(str(p))
    assert out[1] == (Token.MOVE, 10)
    assert out[2] == (Token.LEFT, 90)
    assert out[3] == (Token.INFECT, 0)


def test_lexer_unrecognized_command_raises_token_error(tmp_path):
    p = tmp_path / "prog.txt"
    p.write_text("notacommand 1\n")

    lexer = Lexer(language_code="en")
    with pytest.raises(TokenError):
        lexer.read_source(str(p))


def test_command_factory_builds_expected_command_classes():
    factory = CommandFactory()
    token_map = {
        1: (Token.MOVE, 5),
        2: (Token.INFECT, 0),
        3: (Token.SETSHAPE, 7),  # current lexer treats arg as numeric
    }

    cmds = factory.build(token_map)
    assert isinstance(cmds[0], MoveCommand)
    assert isinstance(cmds[1], InfectCommand)
    assert isinstance(cmds[2], SetShapeCommand)

def test_darwin_lexer_parses_spanish_commands(tmp_path):
    p = tmp_path / "darwin_es.txt"
    p.write_text(
        "avanzar 10\n"
        "derecha 90\n"
        "infectar\n",
        encoding="utf-8",
    )

    lexer = Lexer(language_code="es")
    out = lexer.read_source(str(p))

    assert out[1] == (Token.MOVE, 10)
    assert out[2] == (Token.RIGHT, 90)
    assert out[3] == (Token.INFECT, 0.0)


def test_darwin_lexer_parses_chinese_commands(tmp_path):
    p = tmp_path / "darwin_zh.txt"
    p.write_text(
        "qianjin 3\n"
        "zuozhuan 90\n"
        "qu 1\n",
        encoding="utf-8",
    )

    lexer = Lexer(language_code="zh")
    out = lexer.read_source(str(p))

    assert out[1] == (Token.MOVE, 3)
    assert out[2] == (Token.LEFT, 90)
    assert out[3] == (Token.GO, 1)