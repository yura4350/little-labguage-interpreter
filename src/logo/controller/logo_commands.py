from .command import Command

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

class LeftTurnCommand(Command):
    def __init__(self, value):
        super().__init__()
        self.value = value
    
    def execute(self, world, view):
        # Move the turtle from the model
        for turtle_id in world.active_turtle_ids:
            turtle = world.turtles[turtle_id]
            turtle.turn(self.value)
        
        # Create/select the visual turtle
        turtle_view = view.get_or_create_view(turtle_id)

        # Sync the view and model logic
        turtle_view.update(turtle)

class RightTurnCommand(Command):
    def __init__(self, value):
        super().__init__()
        self.value = -value
    
    def execute(self, world, view):
        # Move the turtle from the model
        for turtle_id in world.active_turtle_ids:
            turtle = world.turtles[turtle_id]
            turtle.turn(self.value)
        
        # Create/select the visual turtle
        turtle_view = view.get_or_create_view(turtle_id)

        # Sync the view and model logic
        turtle_view.update(turtle)

class PenUpCommand(Command):
    def __init__(self):
        super().__init__()
    
    def execute(self, world, view):
        # Move the turtle from the model
        for turtle_id in world.active_turtle_ids:
            turtle = world.turtles[turtle_id]
            turtle.set_pen_down(False)
        
        # Create/select the visual turtle
        turtle_view = view.get_or_create_view(turtle_id)

        # Sync the view and model logic
        turtle_view.update(turtle)

class PenDownCommand(Command):
    def __init__(self):
        super().__init__()
  
    def execute(self, world, view):
        # Move the turtle from the model
        for turtle_id in world.active_turtle_ids:
            turtle = world.turtles[turtle_id]
            turtle.set_pen_down(True)
        
        # Create/select the visual turtle
        turtle_view = view.get_or_create_view(turtle_id)

        # Sync the view and model logic
        turtle_view.update(turtle)

class ShowTurtleCommand(Command):
    def __init__(self):
        super().__init__()

    def execute(self, world, view):
        for turtle_id in world.active_turtle_ids:
            # Model Update
            model_turtle = world.turtles[turtle_id]
            model_turtle.set_visible(True)
            
            # View Update
            t_view = view.get_or_create_view(turtle_id)
            t_view.update(model_turtle)

class HideTurtleCommand(Command):
    def __init__(self):
        super().__init__()

    def execute(self, world, view):
        for turtle_id in world.active_turtle_ids:
            # Model Update
            model_turtle = world.turtles[turtle_id]
            model_turtle.set_visible(False)
            
            # View Update
            t_view = view.get_or_create_view(turtle_id)
            t_view.update(model_turtle)

class HomeCommand(Command):
    def __init__(self):
        super().__init__()

    def execute(self, world, view):
        for turtle_id in world.active_turtle_ids:
            # Model Update
            model_turtle = world.turtles[turtle_id]
            model_turtle.x = 0
            model_turtle.y = 0
            
            # View Update
            t_view = view.get_or_create_view(turtle_id)
            t_view.update(model_turtle)

class StampCommand(Command):
    def __init__(self):
        super().__init__()

    def execute(self, world, view):
        for turtle_id in world.active_turtle_ids:

            # Only need to adjust the view
            t_view = view.get_or_create_view(turtle_id)
            t_view.stamp()

class TellCommand(Command):
    def __init__(self, turtle_ids):
        super().__init__()
        self.turtle_ids = turtle_ids  # e.g., [1, 2, 3]

    def execute(self, world, view):
        # Update Model
        world.set_active_turtles(self.turtle_ids)
        
        # Update view
        for id in self.turtle_ids:
            # This creates the visual representation if it doesn't exist yet
            t_view = view.get_or_create_view(id)
            
            # Sync position
            if id in world.turtles:
                t_view.update(world.turtles[id])