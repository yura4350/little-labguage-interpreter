from turtle import Screen
from logo.view.turtle_view import TurtleView

class ScreenView:
    """
    Manages the screen.
    Responsible for the window, background, and managing the list of TurtleViews
    """
    def __init__(self, width=800, height=600):
        self.screen = Screen()
        self.screen.setup(width, height)
        self.screen.title("Interpreter: Logo")

        self.active_turtle_views = {}
    
    def get_or_create_view(self, turtle_id):
        """
        Returns the TurtleView for a specific ID.
        If TurtleView doesn't exist, creates it
        """
        if turtle_id not in self.active_turtle_views:
            new_turtle_view = TurtleView(turtle_id)
            self.active_turtle_views[turtle_id] = new_turtle_view
        
        return self.active_turtle_views[turtle_id]

    def refresh(self):
        """Tells the screen to render the latest changes."""
        self.screen.update()