from __future__ import annotations
from typing import Callable, Sequence


def partial_derivative(
    f: Callable[..., float],
    point: Sequence[float],
    var_index: int,
    h: float = 1e-5,
) -> float:
    """Compute partial derivative of f(*point) with respect to variable at var_index."""
    if not callable(f):
        raise TypeError("f must be callable.")
    if h <= 0:
        raise ValueError("Step size h must be positive.")
    if not (0 <= var_index < len(point)):
        raise IndexError("var_index out of range.")

    p_plus = list(point)
    p_minus = list(point)
    p_plus[var_index] += h
    p_minus[var_index] -= h
    return (f(*p_plus) - f(*p_minus)) / (2.0 * h)


def gradient(
    f: Callable[..., float],
    point: Sequence[float],
    h: float = 1e-5,
) -> list[float]:
    """Compute the gradient vector of f at the given point."""
    return [partial_derivative(f, point, i, h=h) for i in range(len(point))]


__all__ = ["partial_derivative", "gradient"]
