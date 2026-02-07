from abc import ABC, abstractmethod


class Command(ABC):
    @abstractmethod
    def __init__(self):
        pass

    @abstractmethod
    def execute(self, turtle, world=None):
        pass