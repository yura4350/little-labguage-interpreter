import pytest
from src.logo.model.world import World
from src.logo.model.turtle import Turtle

def test_initialization_one_active_turtle():
    """Verify world starts with Turtle 1 active."""
    w = World()
    assert 1 in w.turtles
    assert w.active_turtle_ids == [1]
    
    # Check that we get exactly one object back
    active = w.get_active_turtles()
    assert len(active) == 1
    assert active[0] == w.turtles[1]

def test_create_new_turtle():
    """Verify we can manually create a turtle."""
    w = World()
    w.create_turtle(2)
    
    assert 2 in w.turtles
    # Creating it should NOT automatically make it active
    assert 2 not in w.active_turtle_ids

def test_tell_command_creates_two_turtles():
    """
    Test the critical TELL logic:
    TELL [2 3] should create 2 and 3, and make them the active set.
    """
    w = World()
    
    # Run TELL 2 3
    w.set_active_turtles([2, 3])
    
    # Verify creation
    assert 2 in w.turtles
    assert 3 in w.turtles
    
    # Verify selection
    assert w.active_turtle_ids == [2, 3]
    
    # Verify Turtle 1 is NOT selected anymore
    assert 1 not in w.active_turtle_ids
    
    # Verify getting objects
    active_objs = w.get_active_turtles()
    assert len(active_objs) == 2
    assert w.turtles[2] in active_objs
    assert w.turtles[3] in active_objs

def test_tell_switching():
    """Verify switching back and forth doesn't lose data."""
    w = World()
    
    # Move Turtle 1 (Simulated)
    w.turtles[1].x = 50 
    
    # Switch to Turtle 2
    w.set_active_turtles([2])
    assert w.active_turtle_ids == [2]
    
    # Switch back to Turtle 1
    w.set_active_turtles([1])
    
    # Verify Turtle 1 is still at x=50 (state preserved)
    active = w.get_active_turtles()
    assert active[0].x == 50