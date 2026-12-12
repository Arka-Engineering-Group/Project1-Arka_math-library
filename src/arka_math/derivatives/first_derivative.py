from __future__ import annotations
from typing import Callable


def _validate(f: Callable[[float], float], h: float) -> None:
    if not callable(f):
        raise TypeError("f must be callable.")
    if h <= 0:
        raise ValueError("Step size h must be positive.")


def derivative_forward(f: Callable[[float], float], x: float, h: float = 1e-5) -> float:
    """First derivative using forward finite difference."""
    _validate(f, h)
    return (f(x + h) - f(x)) / h


def derivative_backward(f: Callable[[float], float], x: float, h: float = 1e-5) -> float:
    """First derivative using backward finite difference."""
    _validate(f, h)
    return (f(x) - f(x - h)) / h


def derivative_central(f: Callable[[float], float], x: float, h: float = 1e-5) -> float:
    """First derivative using central finite difference."""
    _validate(f, h)
    return (f(x + h) - f(x - h)) / (2.0 * h)


def tangent_slope(f: Callable[[float], float], x: float, h: float = 1e-5) -> float:
    """Return the slope of the tangent line to f at x."""
    return derivative_central(f, x, h)


__all__ = ["derivative_forward", "derivative_backward", "derivative_central", "tangent_slope"]
