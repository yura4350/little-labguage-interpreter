from turtle import width
from src.core.model.world_base import WorldBase
from .turtle import Turtle


class LogoWorld(WorldBase):
    """
    Holds all turtles and manages which ones are active.
    Supports per-turtle programs (Darwin-like execution).
    """

    def __init__(self, width=800, height=600, home = (0, 0)):
        self.turtles = {}
        self.active_turtle_ids = []
        self.programs = {}   # turtle_id -> list[Command]
        self.cursors = {}    # turtle_id -> current command index

        # Used by Logo to let new turtles join mid-program
        self.current_program = None
        self.current_cmd_index = 0

        self.width = width
        self.height = height

        # set home position
        self.home_x, self.home_y = home
        self.home_heading = 90

        # Create 1 default turtle
        self.create_turtle(1)
        self.set_active_turtles([1])

    def create_turtle(self, turtle_id):
        if turtle_id not in self.turtles:
            self.turtles[turtle_id] = Turtle(
                id=turtle_id,
                x=self.home_x,
                y=self.home_y,
                heading=self.home_heading,
            )
        
    def send_turtle_home(self, turtle):
        turtle.x = self.home_x
        turtle.y = self.home_y
        turtle.heading = self.home_heading

    def add_entity(self, entity: Turtle):
        self.turtles[entity.id] = entity
        if entity.id not in self.active_turtle_ids:
            self.active_turtle_ids.append(entity.id)

    def set_entities(self, entities: list[Turtle]):
        self.turtles = {t.id: t for t in entities}
        self.active_turtle_ids = [t.id for t in entities]

    def set_active_turtles(self, turtle_ids):
        for tid in turtle_ids:
            if tid not in self.turtles:
                self.create_turtle(tid)

            # If a turtle is activated mid-program, let it join at current index
            if tid not in self.programs and self.current_program is not None:
                self.programs[tid] = self.current_program
                self.cursors[tid] = self.current_cmd_index

        self.active_turtle_ids = list(turtle_ids)

    def get_active_turtles(self):
        return [self.turtles[tid] for tid in self.active_turtle_ids]

    def set_program(self, turtle_id: int, commands):
        """Assign a program (list of Command) to a turtle."""
        self.programs[turtle_id] = commands
        self.cursors[turtle_id] = 0

    def step(self):
        """
        Darwin-like execution:
        each active turtle executes ONE command per step.
        """
        for tid in list(self.active_turtle_ids):
            if tid not in self.programs:
                continue
            commands = self.programs[tid]
            if not commands:
                continue
            idx = self.cursors.get(tid, 0)
            command = commands[idx]

            turtle = self.turtles[tid]
            command.execute(turtle, self)  # view handled elsewhere
            self.cursors[tid] = (idx + 1) % len(commands)