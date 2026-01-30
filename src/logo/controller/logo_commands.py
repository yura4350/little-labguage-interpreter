from logo.controller.command import Command

class ForwardCommand(Command):
    def __init__(self, value):
        super().__init__()
        self.value = value
    
    def execute(self, world, view):
        # Move the turtle from the model
        for turtle_id in world.active_turtle_ids:
            turtle = world.turtles[turtle_id]
            turtle.move(self.value)
        
        # Create/select the visual turtle
        turtle_view = view.get_or_create_view(turtle_id)

        # Sync the view and model logic
        turtle_view.update(turtle)
        

class BackwardCommand(Command):
    def __init__(self, value):
        super().__init__()
        self.value = -value
    
    def execute(self, world, view):
        # Move the turtle from the model
        for turtle_id in world.active_turtle_ids:
            turtle = world.turtles[turtle_id]
            turtle.move(self.value)
        
        # Create/select the visual turtle
        turtle_view = view.get_or_create_view(turtle_id)

        # Sync the view and model logic
        turtle_view.update(turtle)

