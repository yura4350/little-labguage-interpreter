from abc import ABC, abstractmethod
from .entity_base import EntityBase

class WorldBase(ABC):
    """Base class for all worlds in the system"""
    @abstractmethod
    def add_entity(self, entity: EntityBase):
        """Add an entity to the world"""
        pass
    
    @abstractmethod
    def step(self):
        """Step the world"""
        pass