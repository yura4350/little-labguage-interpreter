from src.logo.controller.lexer import Lexer
from src.logo.controller.tokens import Token
from src.logo.controller.command_factory import CommandFactory
from src.logo.controller.logo_commands import ForwardCommand, TellCommand, PenUpCommand


def test_logo_lexer_parses_core_tokens_and_tell(tmp_path):
    p = tmp_path / "logo.txt"
    p.write_text(
        "fd 50 rt 90\n"
        "tell 1 2 3\n"
        "penup\n"
        "# comment only\n"
        "unknown 9\n"
    )

    lexer = Lexer(language_code="en")
    out = lexer.read_source(path=str(p))

    assert out[0] == (Token.FORWARD, [50.0])
    assert out[1] == (Token.RIGHT, [90.0])
    assert out[2] == (Token.TELL, [1.0, 2.0, 3.0])
    assert out[3] == (Token.PEN_UP, [])


def test_logo_command_factory_builds_expected_commands():
    factory = CommandFactory()
    token_stream = [
        (Token.FORWARD, [10.0]),
        (Token.TELL, [1.0, 2.0]),
        (Token.PEN_UP, []),
    ]

    commands = factory.build(token_stream)

    assert isinstance(commands[0], ForwardCommand)
    assert isinstance(commands[1], TellCommand)
    assert isinstance(commands[2], PenUpCommand)

def test_logo_lexer_parses_spanish_commands(tmp_path):
    p = tmp_path / "logo_es.txt"
    p.write_text(
        "ava 50 der 90\n"
        "mandar 1 2 3\n"
        "psu\n",
        encoding="utf-8",
    )

    lexer = Lexer(language_code="es")
    out = lexer.read_source(path=str(p))

    assert out[0] == (Token.FORWARD, [50.0])
    assert out[1] == (Token.RIGHT, [90.0])
    assert out[2] == (Token.TELL, [1.0, 2.0, 3.0])
    assert out[3] == (Token.PEN_UP, [])


def test_logo_lexer_spanish_still_accepts_legacy_shortcuts(tmp_path):
    p = tmp_path / "logo_es_legacy.txt"
    p.write_text("fd 10 rt 90\n", encoding="utf-8")

    lexer = Lexer(language_code="es")
    out = lexer.read_source(path=str(p))

    assert out[0] == (Token.FORWARD, [10.0])
    assert out[1] == (Token.RIGHT, [90.0])


def test_logo_lexer_parses_chinese_commands(tmp_path):
    p = tmp_path / "logo_zh.txt"
    p.write_text("qj 30 yz 45\n", encoding="utf-8")

    lexer = Lexer(language_code="zh")
    out = lexer.read_source(path=str(p))

    assert out[0] == (Token.FORWARD, [30.0])
    assert out[1] == (Token.RIGHT, [45.0])