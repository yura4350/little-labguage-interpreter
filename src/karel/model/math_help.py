from math import cos, sin, radians

def cosdeg(theta: float) -> float:
    """Computes cosine with argument in degrees"""
    return cos(radians(theta))


def sindeg(theta: float) -> float:
    """Computes sine with argument given in degrees"""
    return sin(radians(theta))