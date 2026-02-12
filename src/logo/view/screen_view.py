from turtle import Screen
from .turtle_view import TurtleView


class LogoScreenView:
    def __init__(self, width=800, height=600, default_shape=None):
        self.screen = Screen()
        self.screen.setup(width, height)
        self.screen.title("Interpreter: Logo")

        self.default_shape = default_shape
        self.active_turtle_views = {}

        if self.default_shape:
            self.screen.addshape(self.default_shape)

    def get_or_create_view(self, turtle_id):
        if turtle_id not in self.active_turtle_views:
            self.active_turtle_views[turtle_id] = TurtleView(
                turtle_id, default_shape=self.default_shape
            )
        return self.active_turtle_views[turtle_id]

    def refresh(self):
        self.screen.update()