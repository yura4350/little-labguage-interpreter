from core.config.schema import AppConfig
from logo.model.world import TurtleWorld
from logo.view.screen_view import TurtleScreenView
from logo.view.logo_view import LogoView
from logo.controller.logo_controller import LogoController

def build_logo_app(config: AppConfig):
    world = TurtleWorld(config.world.width, config.world.height)
    screen = TurtleScreenView(config.world.width, config.world.height)
    view = LogoView(screen)
    controller = LogoController(world, view)
    return world, screen, view, controller