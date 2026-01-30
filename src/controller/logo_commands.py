from src.controller.command import Command

class ForwardCommand(Command):
    def __init__(self, world, view, value):
        super().__init__(world, view)
        self.value = value
    
    def execute(self):
        active_turtle_ids = self.world.get_active_turtles()

        active_turtles = []
        for active_turtle_id in active_turtle_ids:
            active_turtles.append(self.world.turtles[active_turtle_id])

        for turtle in active_turtles:
            turtle.move(self.value)

class BackwardCommand(Command):
    def __init__(self, world, view, value):
        super().__init__(world, view)
        self.value = -value
    
    def execute(self):
        active_turtle_ids = self.world.get_active_turtles()

        active_turtles = []
        for active_turtle_id in active_turtle_ids:
            active_turtles.append(self.world.turtles[active_turtle_id])

        for turtle in active_turtles:
            turtle.move(self.value)

