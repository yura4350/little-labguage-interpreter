from core.config.loader import load_config
from darwin.model.world import World
from darwin.view.screen_view import ScreenView
from darwin.view.darwin_view import DarwinView
from darwin.controller.darwin_controller import DarwinController
from darwin.model.creature import Creature, Cartesian

def main():
    config = load_config("data/darwin_config_examples/darwin1.json")

    world = World(config.world.width, config.world.height)
    screen = ScreenView(config.world.width, config.world.height)
    view = DarwinView(screen)

    # creatures come from plugin settings
    creatures_cfg = config.plugin.settings.get("creatures", [])
    creatures = []
    for c in creatures_cfg:
        species = c["species"]
        cursor = c.get("cursor", 1)
        pos = c.get("pos", [0, 0])
        heading = c.get("heading", 0)
        color = c.get("color", "red")

        # num_commands will be set after commands are loaded
        creature = Creature(species, 1, Cartesian(pos[0], pos[1]), heading, color)
        creature.set_cursor(cursor)
        creatures.append(creature)

    world.set_creatures(creatures)

    controller = DarwinController(world, view)
    controller.run(config)
    screen.screen.mainloop()

    # After lexing, update creature program lengths and validate species
    # (DarwinController stores the latest program in world.commands)
    if not world.commands:
        raise ValueError("No Darwin commands loaded. Check program_files in config.")

    for creature in world.get_creatures():
        if creature.get_species() not in [c.get("species") for c in creatures_cfg]:
            raise ValueError(f"Creature species {creature.get_species()} not in config.")
        creature.set_num_commands(len(world.commands))

if __name__ == "__main__":
    main()
    
    