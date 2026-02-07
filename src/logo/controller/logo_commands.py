from .command import Command


class ForwardCommand(Command):
    def __init__(self, value):
        super().__init__()
        self.value = value

    def execute(self, world, view):
        for turtle_id in world.active_turtle_ids:
            world.turtles[turtle_id].move(self.value)


class BackwardCommand(Command):
    def __init__(self, value):
        super().__init__()
        self.value = -value

    def execute(self, world, view):
        for turtle_id in world.active_turtle_ids:
            world.turtles[turtle_id].move(self.value)


class LeftTurnCommand(Command):
    def __init__(self, value):
        super().__init__()
        self.value = value

    def execute(self, world, view):
        for turtle_id in world.active_turtle_ids:
            world.turtles[turtle_id].rotate(self.value)


class RightTurnCommand(Command):
    def __init__(self, value):
        super().__init__()
        self.value = -value

    def execute(self, world, view):
        for turtle_id in world.active_turtle_ids:
            world.turtles[turtle_id].rotate(self.value)


class PenUpCommand(Command):
    def __init__(self):
        super().__init__()

    def execute(self, world, view):
        for turtle_id in world.active_turtle_ids:
            world.turtles[turtle_id].set_pen_down(False)


class PenDownCommand(Command):
    def __init__(self):
        super().__init__()

    def execute(self, world, view):
        for turtle_id in world.active_turtle_ids:
            world.turtles[turtle_id].set_pen_down(True)


class ShowTurtleCommand(Command):
    def __init__(self):
        super().__init__()

    def execute(self, world, view):
        for turtle_id in world.active_turtle_ids:
            world.turtles[turtle_id].set_visible(True)


class HideTurtleCommand(Command):
    def __init__(self):
        super().__init__()

    def execute(self, world, view):
        for turtle_id in world.active_turtle_ids:
            world.turtles[turtle_id].set_visible(False)


class HomeCommand(Command):
    def __init__(self):
        super().__init__()

    def execute(self, world, view):
        for turtle_id in world.active_turtle_ids:
            turtle = world.turtles[turtle_id]
            turtle.x = 0
            turtle.y = 0


class StampCommand(Command):
    def __init__(self):
        super().__init__()

    def execute(self, world, view):
        for turtle_id in world.active_turtle_ids:
            world.turtles[turtle_id].stamp_requested = True


class TellCommand(Command):
    def __init__(self, turtle_ids):
        super().__init__()
        self.turtle_ids = turtle_ids

    def execute(self, world, view):
        world.set_active_turtles(self.turtle_ids)