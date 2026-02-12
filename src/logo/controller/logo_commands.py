from .command import Command


class ForwardCommand(Command):
    def __init__(self, value):
        super().__init__()
        self.value = value

    def execute(self, turtle, world=None):
        turtle.move(self.value)


class BackwardCommand(Command):
    def __init__(self, value):
        super().__init__()
        self.value = -value

    def execute(self, turtle, world=None):
        turtle.move(self.value)


class LeftTurnCommand(Command):
    def __init__(self, value):
        super().__init__()
        self.value = value

    def execute(self, turtle, world=None):
        turtle.rotate(self.value)


class RightTurnCommand(Command):
    def __init__(self, value):
        super().__init__()
        self.value = -value

    def execute(self, turtle, world=None):
        turtle.rotate(self.value)


class PenUpCommand(Command):
    def __init__(self):
        super().__init__()

    def execute(self, turtle, world=None):
        turtle.set_pen_down(False)


class PenDownCommand(Command):
    def __init__(self):
        super().__init__()

    def execute(self, turtle, world=None):
        turtle.set_pen_down(True)


class ShowTurtleCommand(Command):
    def __init__(self):
        super().__init__()

    def execute(self, turtle, world=None):
        turtle.set_visible(True)


class HideTurtleCommand(Command):
    def __init__(self):
        super().__init__()

    def execute(self, turtle, world=None):
        turtle.set_visible(False)


class HomeCommand(Command):
    def __init__(self):
        super().__init__()

    def execute(self, turtle, world=None):
        if world is not None and hasattr(world, "send_turtle_home"):
            world.send_turtle_home(turtle)
        else:
            turtle.x = 0
            turtle.y = 0
            turtle.heading = 0


class StampCommand(Command):
    def __init__(self):
        super().__init__()

    def execute(self, turtle, world=None):
        turtle.stamp_requested = True


class TellCommand(Command):
    def __init__(self, turtle_ids):
        super().__init__()
        self.turtle_ids = turtle_ids
        self.requires_world = True

    def execute(self, turtle=None, world=None):
        world.set_active_turtles(self.turtle_ids)