from abc import ABC, abstractmethod
from .entity_base import EntityBase

class WorldBase(ABC):
    """Base class for all worlds in the system"""
    @abstractmethod
    def add_entity(self, entity: EntityBase):
        """Add an entity to the world"""
        pass

    @abstractmethod
    def remove_entity(self, entity: EntityBase):
        """Remove an entity from the world"""
        pass
    
    @abstractmethod
    def set_entity(self, entity: EntityBase, position: tuple[float, float], heading: float):
        """Set the position and heading of an entity"""
        pass
    
    @abstractmethod
    def get_entity(self, position: tuple[float, float]) -> EntityBase:
        """Get an entity at the given position"""
        pass
    
    @abstractmethod
    def step(self):
        """Step the world"""
        pass

    @abstractmethod
    def get_width(self) -> float:
        """Get the width of the world"""
        pass
    
    @abstractmethod
    def get_height(self) -> float:
        """Get the height of the world"""
        pass