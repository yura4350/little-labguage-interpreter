from src.logo.model.world import LogoWorld
from src.logo.model.turtle import Turtle as LogoTurtle


class DummyCommand:
    def __init__(self):
        self.calls = 0

    def execute(self, turtle, world=None):
        self.calls += 1


def test_world_initializes_with_default_turtle():
    world = LogoWorld()
    active = world.get_active_turtles()
    assert len(active) == 1
    assert active[0].id == 1


def test_world_step_executes_one_command_per_active_turtle_and_wraps():
    world = LogoWorld()
    cmd1 = DummyCommand()
    cmd2 = DummyCommand()
    program = [cmd1, cmd2]

    world.set_program(1, program)

    world.step()
    assert cmd1.calls == 1
    assert cmd2.calls == 0

    world.step()
    assert cmd1.calls == 1
    assert cmd2.calls == 1

    # wraps back to first command
    world.step()
    assert cmd1.calls == 2


def test_set_active_turtles_new_turtle_joins_current_program():
    world = LogoWorld()

    cmd = DummyCommand()
    program = [cmd]
    world.current_program = program
    world.current_cmd_index = 0
    world.set_program(1, program)

    # activate new turtle mid-program
    world.set_active_turtles([1, 2])

    assert 2 in world.programs
    assert world.cursors[2] == 0

    world.step()
    # command executed for turtle 1 and turtle 2
    assert cmd.calls == 2


def test_logo_turtle_move_rotate_pen_visibility():
    t = LogoTurtle(id=7, x=0, y=0, heading=0, visible=True, is_pen_down=True)

    t.move(10)
    assert round(t.x, 5) == 10
    assert round(t.y, 5) == 0

    t.rotate(90)
    assert t.get_heading() == 90

    t.set_pen_down(False)
    assert t.is_pen_down is False

    t.set_visible(False)
    assert t.visible is False

def test_world_initial_turtle_starts_at_configured_home():
    world = LogoWorld(home=(120, -80))
    t = world.get_active_turtles()[0]
    assert t.get_position() == (120, -80)

def test_new_turtle_created_via_set_active_turtles_uses_home():
    world = LogoWorld(home=(30, 40))
    world.set_active_turtles([1, 2])
    t2 = world.turtles[2]
    assert t2.get_position() == (30, 40)

from src.logo.controller.logo_commands import HomeCommand

def test_home_command_uses_world_home():
    world = LogoWorld(home=(50, -25))
    t = world.get_active_turtles()[0]
    t.move(100)
    t.rotate(45)

    HomeCommand().execute(t, world)

    assert t.get_position() == (50, -25)
    assert t.get_heading() == world.home_heading