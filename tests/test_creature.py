from src.darwin.model.creature import Creature, Cartesian


creature1 = Creature("marcher", 2, Cartesian(400, 400))
creature2 = Creature("complete", 10, Cartesian(398, 398))


def test_move():
    """Verifies that move correctly adjusts creatures' positions"""
    creature1.move(Cartesian(10, 15))
    assert creature1.get_x() == 410
    assert creature1.get_y() == 415
    creature1.move(Cartesian(-10, -15))
    assert creature1.get_x() == 400
    assert creature1.get_y() == 400


def test_rotate():
    """Verifies that rotate properly turns creatures"""
    creature1.rotate(15)
    assert creature1.get_theta() == 15
    creature1.rotate(-15)
    assert creature1.get_theta() == 0


def test_dist_squared():
    """Verifies distance squared calculation is correct"""
    assert creature1.dist_squared(creature2) == 8
    assert creature2.dist_squared(creature1) == creature1.dist_squared(creature2)


def test_max_range():
    """Verifies max_range calculation is correct"""
    max_range = creature1.max_range()
    assert max_range.x == 404
    assert max_range.y == 400
    creature1.rotate(90)
    max_range = creature1.max_range()
    assert max_range.x == 400
    assert max_range.y == 396
    creature1.rotate(-90)


def test_infect():
    """Verfies infect correctly changes the appropriate fields in the infected creature"""
    creature1.infect(creature2)
    assert creature2.get_species() == "marcher"
    creature2.set_species("complete")


def test_is_same():
    """Verifies that creature correctly detects another of its species"""
    assert not creature1.is_same(creature2)
    creature1.set_species("complete")
    assert creature1.is_same(creature2)
    creature1.set_species("marcher")

def test_sees():
    """Verifies that a creature sees a creature right infront of it"""
    creature2.rotate(-45)
    assert creature2.sees(creature1), f"{creature2.max_range()}, {creature1.get_coords()}"
    assert not creature1.sees(creature2)
    creature2.rotate(45)

def test_sees_wall():
    """Verifies that a creature sees a wall right infront of it"""
    WORLD_WIDTH = 800
    WORLD_HEIGHT = 800
    assert not creature1.sees_wall(WORLD_WIDTH, WORLD_HEIGHT)
    creature2.move(Cartesian(400, 0))
    assert creature2.sees_wall(WORLD_WIDTH, WORLD_HEIGHT)
    creature1.rotate(135)
    creature1.move(Cartesian(-400, -400))
    assert creature1.sees_wall(WORLD_WIDTH, WORLD_HEIGHT)
    creature1.move(Cartesian(799, 799))
    assert not creature1.sees_wall(WORLD_WIDTH, WORLD_HEIGHT)