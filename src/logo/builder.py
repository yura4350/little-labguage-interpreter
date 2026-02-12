from src.core.config.schema import AppConfig
from src.core.config.assets import collect_logo_assets
from src.logo.model.world import LogoWorld
from src.logo.view.screen_view import LogoScreenView
from src.logo.view.logo_view import LogoView
from src.logo.controller.logo_controller import LogoController


def build_logo_app(config: AppConfig):
    world = LogoWorld(config.world.width, config.world.height, home=config.home)

    logo_assets = collect_logo_assets(config)
    screen = LogoScreenView(
        config.world.width,
        config.world.height,
        default_shape=logo_assets["default_image"],
    )

    view = LogoView(screen)
    controller = LogoController(world, view, config.language)
    return world, screen, view, controller