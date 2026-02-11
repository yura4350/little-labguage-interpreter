from abc import ABC, abstractmethod

class ViewBase(ABC):
    """Base class for all views in the system"""

    @abstractmethod
    def draw(self, world):
        """Draw the world"""
        pass

    @abstractmethod
    def update(self):
        """Update the view"""
        pass