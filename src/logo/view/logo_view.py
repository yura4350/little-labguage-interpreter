from core.view.view_base import ViewBase
from .screen_view import TurtleScreenView

class LogoView(ViewBase):
    def __init__(self, screen_view: TurtleScreenView):
        self.screen_view = screen_view

    def draw(self, world):
        for turtle in world.get_active_turtles():
            view = self.screen_view.get_or_create_view(turtle.id)
            view.update(turtle)

            # Handle stamp requests separately
            if getattr(turtle, "stamp_requested", False):
                view.stamp()
                turtle.stamp_requested = False

    def update(self):
        self.screen_view.refresh()