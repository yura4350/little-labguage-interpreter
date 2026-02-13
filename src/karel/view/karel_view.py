from src.core.view.view_base import ViewBase
from .screen_view import KarelScreenView

class KarelView(ViewBase):
    def __init__(self, screen_view: KarelScreenView):
        self.screen_view = screen_view

    def draw(self, world):
        view = self.screen_view.get_or_create_view(world.robot)
        view.update(world.robot)

    def update(self):
        self.screen_view.refresh()