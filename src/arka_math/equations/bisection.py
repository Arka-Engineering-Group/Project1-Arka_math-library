from __future__ import annotations
from typing import Callable


def bisection(
    f: Callable[[float], float],
    a: float,
    b: float,
    tol: float = 1e-6,
    max_iter: int = 100,
) -> float:
    """Find a root of f(x) = 0 on [a, b] using the bisection method."""
    if not callable(f):
        raise TypeError("f must be callable.")
    fa, fb = f(a), f(b)
    if fa == 0:
        return float(a)
    if fb == 0:
        return float(b)
    if fa * fb > 0:
        raise ValueError("f(a) and f(b) must have opposite signs.")

    c = (a + b) / 2.0
    for _ in range(max_iter):
        c = (a + b) / 2.0
        fc = f(c)
        if abs(fc) <= tol or (b - a) / 2.0 < tol:
            return c
        if fa * fc < 0:
            b, fb = c, fc
        else:
            a, fa = c, fc
    return c


__all__ = ["bisection"]
