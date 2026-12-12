from __future__ import annotations

PI: float = 3.141592653589793
TWO_PI: float = 2.0 * PI


def degree_to_radian(degree: float) -> float:
    """Convert angle from degrees to radians."""
    return (degree * PI) / 180.0


def radian_to_degree(radian: float) -> float:
    """Convert angle from radians to degrees."""
    return (radian * 180.0) / PI


def _reduce_angle(x: float) -> float:
    """Reduce angle x (in radians) to the range [-pi, pi] for numerical stability."""
    x = x % TWO_PI
    if x > PI:
        x -= TWO_PI
    return x


def sin(x: float, terms: int = 20) -> float:
    """Compute sin(x) using Taylor series (x in radians)."""
    if terms <= 0:
        raise ValueError("terms must be a positive integer.")
    x = _reduce_angle(float(x))
    term = x
    total = x
    x_sq = x * x
    for i in range(1, terms):
        term *= -x_sq / ((2 * i) * (2 * i + 1))
        total += term
    return total


def cos(x: float, terms: int = 20) -> float:
    """Compute cos(x) using Taylor series (x in radians)."""
    if terms <= 0:
        raise ValueError("terms must be a positive integer.")
    x = _reduce_angle(float(x))
    term = 1.0
    total = 1.0
    x_sq = x * x
    for i in range(1, terms):
        term *= -x_sq / ((2 * i - 1) * (2 * i))
        total += term
    return total


__all__ = ["PI", "degree_to_radian", "radian_to_degree", "sin", "cos"]
