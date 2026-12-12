from __future__ import annotations
from typing import Callable
from ..derivatives.first_derivative import derivative_central


def newton_raphson(
    f: Callable[[float], float],
    x0: float,
    df: Callable[[float], float] | None = None,
    tol: float = 1e-7,
    max_iter: int = 100,
) -> tuple[float, int]:
    """
    Find a root of f(x) = 0 starting at x0 using Newton-Raphson.
    If df is None, central numerical derivative is used automatically.
    Returns (root, iterations).
    """
    if not callable(f):
        raise TypeError("f must be callable.")
    deriv = df if df is not None else (lambda val: derivative_central(f, val))

    x = float(x0)
    for iteration in range(1, max_iter + 1):
        slope = deriv(x)
        if abs(slope) < 1e-14:
            raise ZeroDivisionError(f"Derivative near zero at x = {x}; Newton-Raphson failed.")
        x_next = x - f(x) / slope
        if abs(x_next - x) <= tol:
            return x_next, iteration
        x = x_next

    raise RuntimeError(f"Newton-Raphson did not converge within {max_iter} iterations.")


__all__ = ["newton_raphson"]
