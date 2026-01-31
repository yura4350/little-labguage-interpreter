from darwin.view.vizualizer import Vizualizer
from darwin.model.world import World
from darwin.controller.lexer import Lexer
import logging
import time
from darwin.model.creature import Creature, Cartesian

def main():
    """Main function to run a darwin simulation. Right now, creatures must be hardcoded into main"""
    logging.basicConfig(filename='phase1_log.txt')
    width = 800
    height = 800
    species_names: list[str] = ["marcher", "complete", "turner"]
    creatures: list[Creature] = [
        Creature("marcher", 2, Cartesian(100, 100)),
        Creature("complete", 10, Cartesian(200, 200)),
        Creature("turner", 11, Cartesian(-300, 300)),
        Creature("turner", 11, Cartesian(300, -300)),
        Creature("turner", 11, Cartesian(-300, -300)),
        Creature("turner", 11, Cartesian(-150, -150)),
        Creature("turner", 11, Cartesian(-171, -131)),
        Creature("turner", 11, Cartesian(-195, -211)),
    ]
    commands = Lexer.lex(species_names)
    world = World(commands, width, height)
    viz = Vizualizer(world)
    world.set_creatures(creatures)
    for i in range(1000):
        world.step()
        time.sleep(0.05)
        logging.info(f"Step {i} complete\n")


if __name__ == "__main__":
    main()