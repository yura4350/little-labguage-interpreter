from core.config.schema import AppConfig
from darwin.model.world import DarwinWorld
from darwin.view.screen_view import DarwinScreenView
from darwin.view.darwin_view import DarwinView
from darwin.controller.darwin_controller import DarwinController
from darwin.model.creature import Creature, Cartesian

def build_darwin_app(config: AppConfig):
    world = DarwinWorld(config.world.width, config.world.height)
    screen = DarwinScreenView(config.world.width, config.world.height)
    view = DarwinView(screen)

    creatures_cfg = config.plugin.settings.get("creatures", [])
    creatures = []
    for c in creatures_cfg:
        species = c["species"]
        pos = c.get("pos", [0, 0])
        heading = c.get("heading", 0)
        color = c.get("color", "red")
        cursor = c.get("cursor", 1)

        creature = Creature(species, 1, Cartesian(pos[0], pos[1]), heading, color)
        creature.set_cursor(cursor)
        creatures.append(creature)

    world.set_creatures(creatures)
    controller = DarwinController(world, view)
    return world, screen, view, controller