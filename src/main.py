from core.config.loader import load_config
from logo.model.world import World
from logo.view.screen_view import ScreenView
from logo.view.logo_view import LogoView
from logo.controller.logo_controller import LogoController

def main():
    config = load_config("data/config_examples/logo/logo1.json")

    world = World(config.world.width, config.world.height)
    screen = ScreenView(config.world.width, config.world.height)
    view = LogoView(screen)

    controller = LogoController(world, view)
    controller.run(config)

if __name__ == "__main__":
    main()