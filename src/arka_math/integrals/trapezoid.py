from __future__ import annotations
from typing import Callable


def trapezoid(f: Callable[[float], float], a: float, b: float, n: int = 1000) -> float:
    """Approximate definite integral of f over [a, b] using the trapezoidal rule."""
    if not callable(f):
        raise TypeError("f must be callable.")
    if n <= 0:
        raise ValueError("n must be a positive integer.")

    h = (b - a) / n
    total = 0.5 * (f(a) + f(b))
    for i in range(1, n):
        total += f(a + i * h)
    return total * h


__all__ = ["trapezoid"]
