from src.controller.command import Command

class ForwardCommand(Command):
    def __init__(self, value):
        super().__init__()
        self.value = value
    
    def execute(self, world, view):
        active_turtle_ids = world.get_active_turtles()

        active_turtles = []
        for active_turtle_id in active_turtle_ids:
            active_turtles.append(world.turtles[active_turtle_id])

        for turtle in active_turtles:
            turtle.move(self.value)

class BackwardCommand(Command):
    def __init__(self, value):
        super().__init__()
        self.value = -value
    
    def execute(self, world, view):
        active_turtle_ids = world.get_active_turtles()

        active_turtles = []
        for active_turtle_id in active_turtle_ids:
            active_turtles.append(world.turtles[active_turtle_id])

        for turtle in active_turtles:
            turtle.move(self.value)

