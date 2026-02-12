from turtle import Screen
from .creature_view import CreatureView


class DarwinScreenView:
    def __init__(self, width=800, height=800, image_paths=None):
        self.screen = Screen()
        self.screen.setup(width, height)
        self.screen.title("Interpreter: Darwin")
        self.views = {}

        for image_path in (image_paths or []):
            self.screen.addshape(image_path)

    def get_or_create_view(self, creature):
        key = id(creature)
        if key not in self.views:
            self.views[key] = CreatureView(creature.color)
        return self.views[key]

    def refresh(self):
        self.screen.update()