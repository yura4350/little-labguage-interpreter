class Tile():
    def __init__(self, beeper=False, robot=False, wallup=False, walldown=False, wallleft=False, wallright=False):
        self.beeper: bool = beeper
        self.robot: bool = robot
        self.wallup: bool = wallup
        self.walldown: bool = walldown
        self.wallleft: bool = wallleft
        self.wallright: bool = wallright

    def set_robot(self, robot):
        self.robot = robot
    
    def set_beeper(self, beeper):
        self.beeper = beeper

    def set_wall(self, up, down, left, right):
        self.wallup = up
        self.walldown = down
        self.wallleft = left
        self.wallright = right

    def set_wall_tuple(self, UDLR: tuple):
        self.wallup = UDLR[0]
        self.walldown = UDLR[1]
        self.wallleft = UDLR[2]
        self.wallright = UDLR[3]

    def is_empty(self):
        return self.beeper or self.robot
    
    def no_walls(self):
        return not (self.wallup or self.walldown or self.wallleft or self.wallright)
    
    def UDLR(self):
        return (self.wallup, self.walldown, self.wallleft, self.wallright)
    

class SetTile():
    """Class to more easily specify which tiles should be walled and how"""
    def __init__(self, x: int, y: int, up: bool = False, down: bool = False, left: bool = False, right: bool = False):
        self.x = x
        self.y = y
        self.up = up
        self.down = down
        self.left = left
        self.right = right

    def as_tuple(self):
        return (self.up, self.down, self.left, self.right)
