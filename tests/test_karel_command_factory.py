from src.karel.controller.karel_commands import *
from src.karel.controller.tokens import *
from src.karel.controller.command_factory import CommandFactory
from pytest import raises

factory = CommandFactory()
tokens1 = [CommandToken.MOVE, CommandToken.PICK_BEEPER, CommandToken.PUT_BEEPER, CommandToken.TURN_LEFT]
tokens2 = [FlowToken.IF, TestToken.FRONT_BLOCKED, FlowToken.THEN, CommandToken.MOVE, CommandToken.TURN_LEFT, FlowToken.END]

def test_build():
    c1 = factory.build(tokens1)
    c2 = factory.build(tokens2)

    assert isinstance(c1[1], PickBeeperCommand)
    assert isinstance(c1[0], MoveCommand)
    assert isinstance(c1[2], PutBeeperCommand)
    assert isinstance(c1[3], LeftCommand)

    assert isinstance(c2[0], IfCommand)
    assert len(c2) == 1