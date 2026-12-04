"""Reconstructed example: command checking only; never drives hardware."""
import math
def validate_joints(angles, limits):
    if len(angles) != len(limits) or not angles:
        raise ValueError("Provide one limit pair per joint")
    for angle, (low, high) in zip(angles, limits):
        if not all(math.isfinite(v) for v in (angle, low, high)) or low > high:
            raise ValueError("Invalid joint values")
        if not low <= angle <= high:
            raise ValueError("Joint command outside configured limits")
    return tuple(angles)
