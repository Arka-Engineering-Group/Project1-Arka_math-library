from __future__ import annotations


def solve_linear(a: float, b: float) -> float:
    """Solve a*x + b = 0 for x."""
    if a == 0:
        if b == 0:
            raise ValueError("Infinite solutions: equation is 0 = 0.")
        raise ValueError("No solution: equation is inconsistent.")
    return -b / a


def solve_quadratic(a: float, b: float, c: float) -> tuple[float | complex, ...]:
    """Solve a*x^2 + b*x + c = 0. Returns a tuple of real or complex roots."""
    if a == 0:
        return (solve_linear(b, c),)
    delta = b * b - 4.0 * a * c
    if delta > 0:
        sqrt_d = delta ** 0.5
        return ((-b + sqrt_d) / (2.0 * a), (-b - sqrt_d) / (2.0 * a))
    if delta == 0:
        return (-b / (2.0 * a),)
    sqrt_d = (-delta) ** 0.5
    real_part = -b / (2.0 * a)
    imag_part = sqrt_d / (2.0 * a)
    return (complex(real_part, imag_part), complex(real_part, -imag_part))


__all__ = ["solve_linear", "solve_quadratic"]
