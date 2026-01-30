from model.turtle import Turtle

class World:
    """
    Class that holds all the turtles
    """
    def __init__(self):
        self.turtles = {}
    
    def add_turtle(self, turtle):
        self.turtles[turtle.id] = turtle
    
    def get_active_turtle(self, id):
        return self.turtles[id]
    
