from src.karel.controller.karel_commands import MoveCommand, PickBeeperCommand, PutBeeperCommand, LeftCommand, IfCommand, WhileCommand
from src.karel.controller.tokens import CommandToken, FlowToken, KarelTestToken, DefToken
from src.karel.controller.command_factory import CommandFactory
from pytest import raises
from src.core.exceptions.token_exception import TokenError

tokens1 = [(CommandToken.MOVE, 1), (CommandToken.PICK_BEEPER, 1), (CommandToken.PUT_BEEPER, 1), (CommandToken.TURN_LEFT, 1)]
tokens2 = [(FlowToken.IF, 1), (KarelTestToken.FRONT_BLOCKED, 1), (FlowToken.THEN, 1), (CommandToken.MOVE, 1), (CommandToken.TURN_LEFT, 1), (FlowToken.END, 1)]
tokens3 = [(FlowToken.WHILE, 1), (KarelTestToken.FRONT_BLOCKED, 1), (FlowToken.DO, 1), (CommandToken.MOVE, 64), (FlowToken.END, 1)]
tokens4 = [(DefToken.DEFINE, 1), ("myfunc", 64), (FlowToken.END, 89)]

def test_build():
    factory = CommandFactory()
    c1 = factory.build(tokens1)
    factory = CommandFactory()
    c2 = factory.build(tokens2)
    factory = CommandFactory()
    c3 = factory.build(tokens3)
    factory = CommandFactory()
    c4 = factory.build(tokens2 + tokens3)
    factory = CommandFactory()

    assert isinstance(c1[1], PickBeeperCommand)
    assert isinstance(c1[0], MoveCommand)
    assert isinstance(c1[2], PutBeeperCommand)
    assert isinstance(c1[3], LeftCommand)

    assert isinstance(c2[0], IfCommand)
    assert len(c2) == 1

    assert isinstance(c3[0], WhileCommand)
    assert len(c4) == 2

    with raises(TokenError):
        factory.build(tokens4)