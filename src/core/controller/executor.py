def execute_commands(commands, world, view, steps=None):
    # assign the same program to all active turtles
    for tid in world.active_turtle_ids:
        world.set_program(tid, commands)

    # if steps not provided, run until program length is complete
    max_steps = steps if steps is not None else len(commands)

    for _ in range(max_steps):
        world.step()
        if view:
            view.draw(world)
            view.update()