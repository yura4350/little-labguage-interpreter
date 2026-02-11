from core.config.loader import load_config
from logo.model.world import TurtleWorld
from logo.view.screen_view import TurtleScreenView
from logo.view.logo_view import LogoView
from logo.controller.logo_controller import LogoController
from darwin.model.world import DarwinWorld
from darwin.view.screen_view import DarwinScreenView
from darwin.view.darwin_view import DarwinView
from darwin.controller.darwin_controller import DarwinController
from darwin.model.creature import Creature, Cartesian

def main():
    config = load_config("data/config_examples/logo/logo1.json")

    if config.app == "logo":
        world = TurtleWorld(config.world.width, config.world.height)
        screen = TurtleScreenView(config.world.width, config.world.height)
        view = LogoView(screen)
        controller = LogoController(world, view)
        controller.run(config)
        screen.screen.mainloop()

    elif config.app == "darwin":

        world = DarwinWorld(config.world.width, config.world.height)
        screen = DarwinScreenView(config.world.width, config.world.height)

        view = DarwinView(screen)

        # creatures come from plugin settings
        creatures_cfg = config.plugin.settings.get("creatures", [])
        creatures = []
        for c in creatures_cfg:
            species = c["species"]
            pos = c.get("pos", [0, 0])
            heading = c.get("heading", 0)
            color = c.get("color", "red")

            # num_commands will be set after commands are loaded
            creature = Creature(species, 1, Cartesian(pos[0], pos[1]), heading, color)
            creature.set_cursor(1)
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