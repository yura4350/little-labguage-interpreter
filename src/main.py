import os
from logo.model.world import World
from logo.view.screen_view import ScreenView
from logo.controller.parser import Parser
from logo.controller.command_converter import CommandConverter

import logging


def main():
    world = World()
    view = ScreenView()
    parser = Parser()
    converter = CommandConverter()

<<<<<<< HEAD
    filename = "data/logo_examples/grid.txt"
=======
    filename = "data/logo_examples/hexagon_dash.txt"
>>>>>>> 8e6ef297d3893d3d64a852d0d276d5ebb13fcb82

    if not os.path.exists(filename):
        logging.error(f"No file with the filename {filename} was found")
        return

    tokens = parser.parse(filename)

    commands = converter.convert(tokens)

    for command in commands:
        command.execute(world, view)

    view.screen.mainloop()


if __name__ == "__main__":
    main()
