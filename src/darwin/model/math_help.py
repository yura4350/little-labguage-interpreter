from math import sin, cos, radians, floor

MAX_RANGE: float = 4.0
MAX_RANGE_SQUARED: float = MAX_RANGE * MAX_RANGE
TAU: float = 0.5
TAU_SQUARED: float = TAU * TAU
HALF_WORLD_DIM = 400
WORLD_WIDTH: int = HALF_WORLD_DIM * 2
WORLD_HEIGHT: int = HALF_WORLD_DIM * 2
STEP_LENGTH: float = 0.05

def cosdeg(theta: float) -> float:
    """Computes cosine with argument in degrees"""
    return cos(radians(theta))


def sindeg(theta: float) -> float:
    """Computes sine with argument given in degrees"""
    return sin(radians(theta))