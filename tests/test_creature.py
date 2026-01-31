import darwin
import pytest


creature1 = darwin.Creature("marcher", 2, darwin.Cartesian(400, 400))
creature2 = darwin.Creature("complete", 10, darwin.Cartesian(398, 398))


def test_move():
    creature1.move(darwin.Cartesian(10, 15))
    assert creature1.get_x() == 410
    assert creature1.get_y() == 415
    creature1.move(darwin.Cartesian(-10, -15))
    assert creature1.get_x() == 400
    assert creature1.get_y() == 400


def test_rotate():
    creature1.rotate(15)
    assert creature1.get_theta() == 15
    creature1.rotate(-15)
    assert creature1.get_theta() == 0


def test_dist_squared():
    assert creature1.dist_squared(creature2) == 8
    assert creature2.dist_squared(creature1) == creature1.dist_squared(creature2)


def test_max_range():
    max_range = creature1.max_range()
    assert max_range.x == 404
    assert max_range.y == 400
    creature1.rotate(90)
    max_range = creature1.max_range()
    assert max_range.x == 400
    assert max_range.y == 396
    creature1.rotate(-90)


def test_infect():
    creature1.infect(creature2)
    assert creature2.get_species() == "marcher"
    creature2.set_species("complete")


def test_is_same():
    assert not creature1.is_same(creature2)
    creature1.set_species("complete")
    assert creature1.is_same(creature2)
    creature1.set_species("marcher")

def test_sees():
    creature2.rotate(-45)
    assert creature2.sees(creature1), f"{creature2.max_range()}, {creature1.get_coords()}"
    assert not creature1.sees(creature2)
    creature2.rotate(45)

def test_sees_wall():
    assert not creature1.sees_wall(darwin.WORLD_WIDTH, darwin.WORLD_HEIGHT)
    creature2.move(darwin.Cartesian(400, 0))
    assert creature2.sees_wall(darwin.WORLD_WIDTH, darwin.WORLD_HEIGHT)
    creature1.rotate(135)
    creature1.move(darwin.Cartesian(-400, -400))
    assert creature1.sees_wall(darwin.WORLD_WIDTH, darwin.WORLD_HEIGHT)
    creature1.move(darwin.Cartesian(799, 799))
    assert not creature1.sees_wall(darwin.WORLD_WIDTH, darwin.WORLD_HEIGHT)