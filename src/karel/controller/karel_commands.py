from .command import Command

class MoveCommand(Command):
    def __init__(self, value):
        super().__init__()
        self.value = value
    def execute(self, robot, world=None):
        robot.move(self.value)
        return False

class LeftCommand(Command):
    def __init__(self, value):
        super().__init__()
        self.value = value
    def execute(self, robot, world=None):
        robot.turn_left()
        return False

class PickBeeperCommand(Command):
    def __init__(self, value):
        self.value = value
    def execute(self, robot, world=None):
        return False
    
class PutBeeperCommand(Command):
    def __init__(self, value):
        self.value = value
    def execute(self, robot, world=None):
        return False
    
class IfCommand(Command):
    def __init__(self, value):
        self.value = value
    def execute(self, robot, world=None):
        return False
    
class ForCommand(Command):
    def __init__(self, value):
        self.value = value
    def execute(self, robot, world=None):
        return False
    
class WhileCommand(Command):
    def __init__(self, value):
        self.value = value
    def execute(self, robot, world=None):
        return False
    
class DefineCommand(Command):
    def __init__(self, value):
        self.value = value
    def execute(self, robot, world=None):
        return False

class CustomCommand(Command):
    def __init__(self, value):
        self.value = value
    def execute(self, robot, world=None):
        return False