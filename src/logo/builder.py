from core.config.schema import AppConfig
from logo.model.world import LogoWorld
from logo.view.screen_view import LogoScreenView
from logo.view.logo_view import LogoView
from logo.controller.logo_controller import LogoController

def build_logo_app(config: AppConfig):
    world = LogoWorld(config.world.width, config.world.height)
    screen = LogoScreenView(config.world.width, config.world.height)
    view = LogoView(screen)
    controller = LogoController(world, view)
    return world, screen, view, controller