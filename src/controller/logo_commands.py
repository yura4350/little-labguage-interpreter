from src.controller.command import Command

class ForwardCommand(Command):
    def __init__(self, value):
        super().__init__()
        self.value = value
    
    def execute(self, world, view):
        active_turtles = world.get_active_turtles()

        for turtle in active_turtles:
            turtle.move(self.value)

class BackwardCommand(Command):
    def __init__(self, value):
        super().__init__()
        self.value = -value
    
    def execute(self, world, view):
        active_turtles = world.get_active_turtles()

        for turtle in active_turtles:
            turtle.move(self.value)

