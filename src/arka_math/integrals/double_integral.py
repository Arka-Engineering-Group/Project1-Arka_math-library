from __future__ import annotations
from typing import Callable


def double_integral(
    f: Callable[[float, float], float],
    x_min: float,
    x_max: float,
    y_min: float,
    y_max: float,
    nx: int = 100,
    ny: int = 100,
) -> float:
    """Approximate double integral of f(x, y) over [x_min, x_max] x [y_min, y_max] using midpoint rule."""
    if not callable(f):
        raise TypeError("f must be callable.")
    if nx <= 0 or ny <= 0:
        raise ValueError("nx and ny must be positive integers.")

    dx = (x_max - x_min) / nx
    dy = (y_max - y_min) / ny
    total = 0.0
    for i in range(nx):
        x = x_min + (i + 0.5) * dx
        for j in range(ny):
            y = y_min + (j + 0.5) * dy
            total += f(x, y)
    return total * dx * dy


__all__ = ["double_integral"]
