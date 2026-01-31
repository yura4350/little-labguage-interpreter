import turtle
from src.darwin.model.world import World

class Vizualizer():

    def __init__(self, world: World):
        self.screen = turtle.Screen()
        self.world = world
        self.screen_width = world.get_width()
        self.screen_height = world.get_height()
        self.screen.canvwidth = self.screen_width
        self.screen.canvheight = self.screen_height

        

