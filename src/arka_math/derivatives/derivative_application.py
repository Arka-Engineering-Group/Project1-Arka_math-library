"""
derivative_application.py
mohammad saleh shakibi - Group 4 (Derivative) - Arka_math Mathematical Library

This module implements:
    1) Numerical derivative calculation
    2) Finding local extrema of a function within a specified interval
    3) Generating the equation of the tangent line at a given point
"""


def derivative(f, x, h=1e-5):
    """
    Estimate the derivative of function f at point x
    using the central difference method.
    """
    if not callable(f):
        raise TypeError("f must be a callable function")

    if h <= 0:
        raise ValueError("h must be a positive number")

    return (f(x + h) - f(x - h)) / (2 * h)


def _refine_root(f, left, right, h, tolerance=1e-10, max_iterations=100):
    """
    Refine a root of the derivative using the bisection method.
    """
    left_slope = derivative(f, left, h)
    right_slope = derivative(f, right, h)

    if abs(left_slope) <= tolerance:
        return left

    if abs(right_slope) <= tolerance:
        return right

    for _ in range(max_iterations):
        middle = (left + right) / 2
        middle_slope = derivative(f, middle, h)

        if abs(middle_slope) <= tolerance:
            return middle

        if abs(right - left) <= tolerance:
            return middle

        if left_slope * middle_slope <= 0:
            right = middle
            right_slope = middle_slope
        else:
            left = middle
            left_slope = middle_slope

    return (left + right) / 2


def _classify_extremum(f, x, step, h, tolerance=1e-7):
    """
    Determine whether x is a local maximum or local minimum
    by checking the derivative on both sides of x.
    """
    probe = step / 2

    left_slope = derivative(f, x - probe, h)
    right_slope = derivative(f, x + probe, h)

    if left_slope > tolerance and right_slope < -tolerance:
        return "Local Maximum"

    if left_slope < -tolerance and right_slope > tolerance:
        return "Local Minimum"

    return None


def find_local_extrema(
    f,
    a,
    b,
    step=0.01,
    h=1e-5,
    derivative_tolerance=1e-7
):
    """
    Find local extrema (local maxima/minima) of function f
    within the interval [a, b].

    Returns:
        A list of tuples in the form:
        (x, f(x), type)
    """
    if not callable(f):
        raise TypeError("f must be a callable function")

    if a >= b:
        raise ValueError("The start of the interval must be smaller than the end")

    if step <= 0:
        raise ValueError("step must be a positive number")

    if h <= 0:
        raise ValueError("h must be a positive number")

    results = []

    previous_x = a
    previous_slope = derivative(f, previous_x, h)

    x = a + step

    while x <= b:
        current_slope = derivative(f, x, h)

        candidate_x = None

        if previous_slope * current_slope < 0:
            candidate_x = _refine_root(f, previous_x, x, h)
        elif abs(current_slope) <= derivative_tolerance:
            candidate_x = x

        if candidate_x is not None and a < candidate_x < b:
            extremum_type = _classify_extremum(f, candidate_x, step, h)

            if extremum_type is not None:
                x_value = round(candidate_x, 4)
                y_value = round(f(candidate_x), 4)

                if x_value == 0:
                    x_value = 0.0
                if y_value == 0:
                    y_value = 0.0

                candidate = (x_value, y_value, extremum_type)

                if not results or abs(candidate[0] - results[-1][0]) > 1e-4:
                    results.append(candidate)

        previous_x = x
        previous_slope = current_slope
        x += step

    return results


def tangent_line_equation(f, x0, h=1e-5):
    """
    Return the equation of the tangent line to function f at x0.
    """
    if not callable(f):
        raise TypeError("f must be a callable function")

    m = derivative(f, x0, h)
    c = f(x0) - m * x0

    sign = "+" if c >= 0 else "-"

    return f"y = {m:.4f}x {sign} {abs(c):.4f}"


__all__ = ["derivative", "find_local_extrema", "tangent_line_equation"]
