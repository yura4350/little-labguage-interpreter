import pytest

from src.darwin.model.world import DarwinWorld
from src.darwin.model.creature import Creature, Cartesian


class DummyCommand:
    def __init__(self):
        self.calls = 0

    def execute(self, creature, world):
        self.calls += 1


def make_creature(species: str, x=0, y=0):
    return Creature(species=species, num_commands=3, cartesian=Cartesian(x, y))


def test_step_no_commands_is_noop():
    world = DarwinWorld()
    c = make_creature("marcher")
    world.set_creatures([c])

    before = c.get_cursor()
    world.step()
    after = c.get_cursor()

    assert before == after


def test_step_executes_species_command_and_increments_cursor(monkeypatch):
    world = DarwinWorld()
    c = make_creature("marcher")
    world.set_creatures([c])

    cmd = DummyCommand()
    world.add_program("marcher", [cmd])

    # keep deterministic order
    monkeypatch.setattr("src.darwin.model.world.shuffle", lambda x: None)

    world.step()

    assert cmd.calls == 1
    # num_commands initially 3, so cursor moves 1 -> 2
    assert c.get_cursor() == 2


def test_set_program_lengths_and_colors():
    world = DarwinWorld()
    c1 = make_creature("marcher")
    c2 = make_creature("turner")
    world.set_creatures([c1, c2])

    world.add_program("marcher", [DummyCommand(), DummyCommand()])
    world.add_program("turner", [DummyCommand()])
    world.colors["marcher"] = "#111111"
    world.colors["turner"] = "#222222"

    world.set_creature_program_lengths()
    world.set_creature_colors()

    # cursor wraps at num_commands, so this checks length assignment indirectly
    c1.set_cursor(2)
    c1.inc_cursor()
    assert c1.get_cursor() == 1  # length=2

    c2.set_cursor(1)
    c2.inc_cursor()
    assert c2.get_cursor() == 1  # length=1

    assert c1.color == "#111111"
    assert c2.color == "#222222"