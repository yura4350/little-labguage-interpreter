from src.core.view.view_base import ViewBase
from .screen_view import DarwinScreenView

class DarwinView(ViewBase):
    def __init__(self, screen_view: DarwinScreenView):
        self.screen_view = screen_view

    def draw(self, world):
        for creature in world.get_creatures():
            view = self.screen_view.get_or_create_view(creature)
            view.update(creature)

    def update(self):
        self.screen_view.refresh()