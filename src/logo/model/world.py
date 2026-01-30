from logo.model.turtle import Turtle # This import because default turtle library exists in Python

class World:
    """
    Class that holds all the turtles
    """
    def __init__(self):
        self.turtles = {}
        self.active_turtle_ids = []

        # Create 1 default turtle
        self.create_turtle(1)
        self.set_active_turtles([1])
    
    def set_active_turtles(self, turtle_ids):
        """
        Implementation of the TELL command.
        1. Creates any turtles that don't exist yet.
        2. Sets them as the ONLY active listeners.
        """
        all_ids = [] # Maybe change the name
        for id in turtle_ids:
            if id not in self.turtles.keys():
                self.create_turtle(id)
            all_ids.append(id)
        
        self.active_turtle_ids = all_ids
    
    def create_turtle(self, turtle_id):
        """Creates a turtle if it doesn't exist"""
        if turtle_id not in self.turtles:
            self.turtles[turtle_id] = Turtle(x=0, y=0, heading=90)
    
    def get_active_turtles(self):
        """Returns a list of Turtle objects that should move"""
        return [self.turtles[id] for id in self.active_turtle_ids]
    
