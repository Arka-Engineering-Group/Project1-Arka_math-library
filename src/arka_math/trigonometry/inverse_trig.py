from __future__ import annotations
from .basic_trig import PI


def _sqrt(x: float, tol: float = 1e-15) -> float:
    """Compute square root of a non-negative real number using Newton's method."""
    if x < 0:
        raise ValueError("Cannot compute real square root of a negative number.")
    if x == 0:
        return 0.0
    guess = x if x >= 1.0 else 1.0
    while True:
        next_guess = 0.5 * (guess + x / guess)
        if abs(next_guess - guess) <= tol * next_guess:
            return next_guess
        guess = next_guess


def _arcsin_series(x: float, tol: float = 1e-15, max_terms: int = 200) -> float:
    """Maclaurin series for arcsin(x), fast-converging for |x| <= 0.5."""
    term = x
    total = x
    x_sq = x * x
    for n in range(1, max_terms + 1):
        term *= x_sq * (2 * n - 1) * (2 * n - 1) / ((2 * n) * (2 * n + 1))
        total += term
        if abs(term) < tol:
            break
    return total


def arcsin(x: float) -> float:
    """Compute arcsin(x) in radians for x in [-1, 1]."""
    x = float(x)
    if x < -1.0 or x > 1.0:
        raise ValueError("Domain error: arcsin(x) is only defined for -1 <= x <= 1.")
    if x == 1.0:
        return PI / 2.0
    if x == -1.0:
        return -PI / 2.0
    if abs(x) <= 0.5:
        return _arcsin_series(x)
    sign = 1.0 if x > 0 else -1.0
    return sign * (PI / 2.0 - 2.0 * _arcsin_series(_sqrt((1.0 - abs(x)) / 2.0)))


def arccos(x: float) -> float:
    """Compute arccos(x) in radians for x in [-1, 1]."""
    return (PI / 2.0) - arcsin(x)


def _arctan_series(x: float, tol: float = 1e-15, max_terms: int = 300) -> float:
    """Maclaurin series for arctan(x), fast-converging for |x| <= 0.5."""
    term = x
    total = x
    x_sq = x * x
    for n in range(1, max_terms + 1):
        term *= -x_sq
        delta = term / (2 * n + 1)
        total += delta
        if abs(delta) < tol:
            break
    return total


def arctan(x: float) -> float:
    """Compute arctan(x) in radians for any real x."""
    x = float(x)
    if x == 0.0:
        return 0.0
    sign = 1.0 if x > 0 else -1.0
    ax = abs(x)
    if ax <= 0.5:
        return sign * _arctan_series(ax)
    if ax <= 1.0:
        return sign * (PI / 4.0 + _arctan_series((ax - 1.0) / (ax + 1.0)))
    return sign * (PI / 2.0 - arctan(1.0 / ax))


__all__ = ["arcsin", "arccos", "arctan"]
