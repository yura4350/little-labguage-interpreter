from .command import Command
from .tokens import KarelTestToken
from src.karel.model.world import KarelWorld

class MoveCommand(Command):
    def __init__(self, value=None):
        super().__init__()
        self.value = value
    def execute(self, robot, world=None):
        robot.move()
        return False

class LeftCommand(Command):
    def __init__(self, value=None):
        super().__init__()
        self.value = value
    def execute(self, robot, world=None):
        robot.rotate()
        return False

class PickBeeperCommand(Command):
    def __init__(self, value=None):
        self.value = value
    def execute(self, robot, world=None):
        robot.pick_beeper()
        return False
    
class PutBeeperCommand(Command):
    def __init__(self, value=None):
        self.value = value
    def execute(self, robot, world=None):
        robot.put_beeper()
        return False
    
class IfCommand(Command):
    def __init__(self, test: KarelTestToken, trueExps: list[Command], falseExps: list[Command] = None):
        self.test = test
        self.trueExps = trueExps
        self.falseExps = falseExps
    def execute(self, robot, world=None):
        if robot.get_test(self.test)():
            for command in self.trueExps:
                command.execute(robot)
        else:
            for command in self.falseExps:
                command.execute(robot)
        return False
    
class IterateCommand(Command):
    def __init__(self, num: int, instructions: list[Command]):
        self.num = num
        self.instructions = instructions
        self.repeat = False
        self.iterator = 0
    def execute(self, robot, world=None):
        if self.iterator < self.num:
            for instruction in self.instructions:
                instruction.execute(robot)
            self.repeat = True
        else:
            self.repeat = False
        return self.repeat
    
class WhileCommand(Command):
    def __init__(self, test: KarelTestToken, instructions: list[Command]):
        self.test = test
        self.instructions = instructions
        self.repeat = False
    def execute(self, robot, world=None):
        if robot.get_test(self.test)(world):
            for instruction in self.instructions:
                instruction.execute(robot)
            self.repeat = True
        else:
            self.repeat = False
        return self.repeat


class DefineCommand(Command):
    """Creating a new definition"""
    def __init__(self, name, instructions):
        self.name = name
        self.instructions = instructions
    def execute(self, robot, world: KarelWorld=None):
        world.add_command(self.name, self.instructions)
        return False
    
class CallCommand(Command):
    """Executing a user definition"""
    def __init__(self, name):
        self.name = name
    def execute(self, robot, world: KarelWorld=None):
        for command in world.get_command(self.name):
            command.execute(robot)
        return False