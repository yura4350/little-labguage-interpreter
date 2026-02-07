from abc import ABC, abstractmethod

class EntityBase(ABC):
    """Base class for all entities in the system"""
    @abstractmethod
    def move(self, value: float):
        """Move the entity by the given value"""
        pass

    @abstractmethod
    def rotate(self, value: float):
        """Rotate the entity by the given value"""
        pass
    
    @abstractmethod
    def get_position(self) -> tuple[float, float]:
        """Get the position of the entity"""
        pass

    @abstractmethod
    def get_heading(self) -> float:
        """Get the heading of the entity"""
        pass