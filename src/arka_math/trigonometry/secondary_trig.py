from __future__ import annotations
from .basic_trig import sin, cos

_EPSILON: float = 1e-12


def tan(x: float, terms: int = 20) -> float:
    """Compute tan(x) = sin(x) / cos(x)."""
    c = cos(x, terms=terms)
    if abs(c) < _EPSILON:
        raise ZeroDivisionError(f"tan({x}) is undefined (cos(x) is zero).")
    return sin(x, terms=terms) / c


def cot(x: float, terms: int = 20) -> float:
    """Compute cot(x) = cos(x) / sin(x)."""
    s = sin(x, terms=terms)
    if abs(s) < _EPSILON:
        raise ZeroDivisionError(f"cot({x}) is undefined (sin(x) is zero).")
    return cos(x, terms=terms) / s


def sec(x: float, terms: int = 20) -> float:
    """Compute sec(x) = 1 / cos(x)."""
    c = cos(x, terms=terms)
    if abs(c) < _EPSILON:
        raise ZeroDivisionError(f"sec({x}) is undefined (cos(x) is zero).")
    return 1.0 / c


def csc(x: float, terms: int = 20) -> float:
    """Compute csc(x) = 1 / sin(x)."""
    s = sin(x, terms=terms)
    if abs(s) < _EPSILON:
        raise ZeroDivisionError(f"csc({x}) is undefined (sin(x) is zero).")
    return 1.0 / s


__all__ = ["tan", "cot", "sec", "csc"]
