from src.core.config.schema import AppConfig
from src.core.config.assets import collect_darwin_assets
from src.darwin.model.world import DarwinWorld
from src.darwin.view.screen_view import DarwinScreenView
from src.darwin.view.darwin_view import DarwinView
from src.darwin.controller.darwin_controller import DarwinController
from src.darwin.model.creature import Creature, Cartesian


def build_darwin_app(config: AppConfig):
    world = DarwinWorld(config.world.width, config.world.height)

    darwin_assets = collect_darwin_assets(config)
    image_paths = []
    if darwin_assets["default_image"]:
        image_paths.append(darwin_assets["default_image"])
    image_paths.extend(darwin_assets["species_images"].values())
    image_paths = list(dict.fromkeys(image_paths))

    screen = DarwinScreenView(
        config.world.width,
        config.world.height,
        image_paths=image_paths,
    )
    view = DarwinView(screen)

    creatures_cfg = config.plugin.settings.get("creatures", [])
    creatures = []
    for c in creatures_cfg:
        species = c["species"]
        pos = c.get("pos", list(config.home))
        heading = c.get("heading", 0)
        color = c.get("color", "red")
        cursor = c.get("cursor", 1)

        shape = darwin_assets["species_images"].get(species)
        if shape is None:
            shape = darwin_assets["default_image"] or "triangle"

        creature = Creature(
            species=species,
            num_commands=1,
            cartesian=Cartesian(pos[0], pos[1]),
            theta=heading,
            color=color,
            shape=shape,
        )
        creature.set_cursor(cursor)
        creatures.append(creature)

    world.set_creatures(creatures)
    controller = DarwinController(world, view, config.language)
    return world, screen, view, controller