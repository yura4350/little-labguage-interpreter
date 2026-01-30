import pytest
import math
from src.logo.model.turtle import Turtle

def test_initialization():
    """Verify the turtle starts with correct default values."""
    t = Turtle(x=10, y=20, heading=90, is_pen_down=False)
    assert t.x == 10
    assert t.y == 20
    assert t.heading == 90
    assert t.is_pen_down is False

def test_turn_basic():
    """Verify simple turning adds to heading."""
    t = Turtle(heading=0)
    t.turn(90)
    assert t.heading == 90
    
    t.turn(-30)
    assert t.heading == 60

def test_turn_wrapping():
    """Verify heading wraps around 360 degrees."""
    t = Turtle(heading=350)
    t.turn(20) # Should become 370 -> 10
    assert t.heading == 10
    
    t.turn(-20) # Should go back to 350 (or -10 -> 350)
    # Python modulo operator handles negatives correctly (-10 % 360 = 350)
    assert t.heading == 350

def test_move_east():
    """Verify moving 0 degrees changes X but not Y."""
    t = Turtle(x=0, y=0, heading=0) # Facing East
    t.move(100)
    
    # Use pytest.approx because floating point math is rarely exact
    # e.g., 100.000000000001 vs 100
    assert t.x == pytest.approx(100)
    assert t.y == pytest.approx(0)

def test_move_north():
    """Verify moving 90 degrees changes Y but not X."""
    t = Turtle(x=0, y=0, heading=90) # Facing North
    t.move(100)
    
    assert t.x == pytest.approx(0)
    assert t.y == pytest.approx(100)

def test_move_complex():
    """Verify moving at an angle (45 degrees)."""
    t = Turtle(x=0, y=0, heading=45)
    t.move(100)
    
    # Expected: 100 * cos(45) approx 70.71
    expected = 100 * math.cos(math.radians(45))
    
    assert t.x == pytest.approx(expected)
    assert t.y == pytest.approx(expected)

def test_pen_state_toggle():
    """Verify pen state toggles correctly."""
    t = Turtle(is_pen_down=True)
    
    t.set_pen_down(False)
    assert t.is_pen_down is False
    
    t.set_pen_down(True)
    assert t.is_pen_down is True