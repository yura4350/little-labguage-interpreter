import pytest
from src.darwin.model.world import World
from src.darwin.model.creature import Creature
from src.darwin.controller.darwin_tokens import Token
from src.darwin.controller.darwin_tokens import Token
from src.darwin.model.creature import Cartesian

@pytest.fixture
def sample_world():
    commands = {
        "species1": [(Token.MOVE, 10), (Token.LEFT, 90)],
        "species2": [(Token.RIGHT, 45), (Token.INFECT, 0)],
    }
    return World(commands, 800, 800)

@pytest.fixture
def sample_creatures():
    return [
        Creature("species1", 0, Cartesian(100, 100)),
        Creature("species2", 1, Cartesian(200, 200)),
    ]

def test_get_width(sample_world):
    """Verifies that the proper width is returned"""
    assert sample_world.get_width() == 800

def test_get_height(sample_world):
    """Verifies that the proper height is returned"""
    assert sample_world.get_height() == 800

def test_set_creatures(sample_world, sample_creatures):
    """Verifies that the proper number of creatures are set"""
    sample_world.set_creatures(sample_creatures)
    assert len(sample_world._World__creatures) == 2

def test_interpret_move(sample_world, sample_creatures):
    """Verifies that move commands are correctly interpreted"""
    sample_world.set_creatures(sample_creatures)
    creature = sample_creatures[0]
    sample_world.interpret(creature)
    assert creature.get_x() == 110
    assert creature.get_y() == 100

def test_interpret_rotate(sample_world, sample_creatures):
    """Verifies that rotate commands are correctly interpreted"""
    sample_world.set_creatures(sample_creatures)
    creature = sample_creatures[0]
    sample_world.interpret(creature)
    sample_world.interpret(creature)
    assert creature.get_theta() == 90

def test_interpret_infect(sample_world, sample_creatures):
    """Verifies that infect commands are properly interpreted"""
    sample_world.set_creatures(sample_creatures)
    creature1, creature2 = sample_creatures
    creature1.rotate(-45)
    sample_world.interpret(creature2)
    assert creature2.get_species() == "species1"

def test_step(sample_world, sample_creatures):
    """Verifies that step commands are properly interpreted"""
    sample_world.set_creatures(sample_creatures)
    sample_world.step()
    # Ensure step runs without errors and creatures are shuffled
    assert len(sample_world._World__creatures) == 2