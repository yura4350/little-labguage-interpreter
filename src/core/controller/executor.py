from core.model.world_base import WorldBase
from core.view.view_base import ViewBase

def step_loop(world: WorldBase, view: ViewBase, steps: int = 1000):
    """Step the world and update the view for the given number of steps"""
    for _ in range(steps):
        world.step()
        if view:
            view.update()