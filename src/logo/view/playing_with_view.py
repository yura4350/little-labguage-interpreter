import time
from turtle_view import TurtleView
from screen_view import ScreenView
import logging


# We make this just so we can pass something to 'update()'
class MockState:
    def __init__(self, x, y, heading):
        self.x = x
        self.y = y
        self.heading = heading
        self.visible = True
        self.is_pen_down = True  # Note: Variable, not function


if __name__ == "__main__":
    logging.info("Initializing Screen...")
    screen = ScreenView()

    # Start at center (0,0) facing North (90)
    current_state = MockState(0, 0, 90)

    logging.info("Spawning Turtle 1...")
    # Get the view (this creates the turtle icon)
    t_view = screen.get_or_create_view(1)

    # Sync it for the first time
    t_view.update(current_state)

    # We will manually change the "MockState" and update the view
    logging.info("Starting Animation Loop...")
    for i in range(4):
        # Move Forward 50 pixels
        current_state.y += 50
        t_view.update(current_state)
        time.sleep(0.5)  # Pause so you can see it move

        # Turn Right 90 degrees
        current_state.heading -= 90
        t_view.update(current_state)
        time.sleep(0.5)

    logging.info("Test Complete. Close the window to exit.")

    # Use the turtle module's mainloop to prevent immediate closing
    import turtle

    turtle.mainloop()
