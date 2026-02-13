from turtle import Screen
from .robot_view import RobotView

class KarelScreenView:
    def __init__(self, width=800, height=800, image_paths=None):
        self.screen = Screen()
        self.screen.setup(width, height)
        self.screen.title("Interpreter: Karel")
        self.views = {}

    def get_or_create_view(self, robot):
        key = id(robot)
        if key not in self.views:
            self.views[key] = RobotView("red")
        return self.views[key]

    def refresh(self):
        self.screen.update()