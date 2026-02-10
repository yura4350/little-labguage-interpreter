from turtle import Turtle

class CreatureView:
    def __init__(self, color="red"):
        self.t = Turtle()
        self.t.penup()
        self.t.color(color, color)

    def update(self, creature):
        self.t.setheading(creature.heading)
        self.t.goto(creature.x, creature.y)
        self.t.shape(creature.get_shape())