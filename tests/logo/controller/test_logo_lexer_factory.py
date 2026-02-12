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