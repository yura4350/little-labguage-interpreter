import os
from src.model.world import World
from src.view.screen_view import ScreenView
from src.controller.parser import Parser
from src.controller.command_converter import CommandConverter

def main():
    world = World()
    view = ScreenView()
    parser = Parser()
    converter = CommandConverter()

    filename = "data/logo_examples/logo_easy_example.txt"

    if not os.path.exists(filename):
        print("No file with this filename was found")
        return

    tokens = parser.parse(filename)

    commands = converter.convert(tokens)

    for command in commands:
        command.execute(world, view)
    
    view.screen.mainloop()

if __name__ == "__main__":
    main()