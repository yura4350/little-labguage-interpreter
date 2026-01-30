from abc import ABC, abstractmethod

class Command(ABC):
    @abstractmethod
    def __init__(self, world, view):
        self.world = world
        self.view = view