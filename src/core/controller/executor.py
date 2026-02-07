def execute_commands(world, view, steps=None):
    max_steps = steps if steps is not None else 0

    for i in range(max_steps):
        # store next command index so new turtles can join mid-run
        world.current_cmd_index = i + 1

        world.step()
        if view:
            view.draw(world)
            view.update()