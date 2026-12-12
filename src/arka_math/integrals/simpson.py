from __future__ import annotations
from typing import Callable


def simpson(f: Callable[[float], float], a: float, b: float, n: int = 1000) -> float:
    """Approximate definite integral of f over [a, b] using Simpson's 1/3 rule."""
    if not callable(f):
        raise TypeError("f must be callable.")
    if n <= 0 or n % 2 != 0:
        raise ValueError("n must be a positive even integer.")

    h = (b - a) / n
    total = f(a) + f(b)
    for i in range(1, n):
        weight = 2.0 if i % 2 == 0 else 4.0
        total += weight * f(a + i * h)
    return (h / 3.0) * total


__all__ = ["simpson"]
