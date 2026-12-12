from __future__ import annotations
from typing import Callable


def _validate(f: Callable[[float], float], n: int) -> None:
    if not callable(f):
        raise TypeError("f must be callable.")
    if n <= 0:
        raise ValueError("n must be a positive integer.")


def left_riemann(f: Callable[[float], float], a: float, b: float, n: int = 1000) -> float:
    """Approximate definite integral using Left Riemann sum."""
    _validate(f, n)
    dx = (b - a) / n
    return sum(f(a + i * dx) for i in range(n)) * dx


def right_riemann(f: Callable[[float], float], a: float, b: float, n: int = 1000) -> float:
    """Approximate definite integral using Right Riemann sum."""
    _validate(f, n)
    dx = (b - a) / n
    return sum(f(a + (i + 1) * dx) for i in range(n)) * dx


def mid_riemann(f: Callable[[float], float], a: float, b: float, n: int = 1000) -> float:
    """Approximate definite integral using Midpoint Riemann sum."""
    _validate(f, n)
    dx = (b - a) / n
    return sum(f(a + (i + 0.5) * dx) for i in range(n)) * dx


__all__ = ["left_riemann", "right_riemann", "mid_riemann"]
