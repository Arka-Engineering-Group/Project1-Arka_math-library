from __future__ import annotations
from typing import Callable


def second_derivative(f: Callable[[float], float], x: float, h: float = 1e-4) -> float:
    """Estimate the second derivative of f at x using central finite difference."""
    if not callable(f):
        raise TypeError("f must be callable.")
    if h <= 0:
        raise ValueError("Step size h must be positive.")
    return (f(x + h) - 2.0 * f(x) + f(x - h)) / (h * h)


def third_derivative(f: Callable[[float], float], x: float, h: float = 1e-3) -> float:
    """Estimate the third derivative of f at x using central finite difference."""
    if not callable(f):
        raise TypeError("f must be callable.")
    if h <= 0:
        raise ValueError("Step size h must be positive.")
    return (f(x + 2.0 * h) - 2.0 * f(x + h) + 2.0 * f(x - h) - f(x - 2.0 * h)) / (2.0 * h ** 3)


__all__ = ["second_derivative", "third_derivative"]
