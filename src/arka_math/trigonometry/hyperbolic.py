from __future__ import annotations

Numeric = int | float

_EXP_OVERFLOW_LIMIT: float = 709.782712893384
_TANH_SATURATION_LIMIT: float = 20.0


def _validate_numeric(x: object, fn_name: str) -> None:
    if type(x) is bool or not isinstance(x, (int, float)):
        raise TypeError(f"[{fn_name}] Argument must be int or float, got {type(x).__name__}")


def _exp_positive(x: float, tol: float = 1e-15, max_terms: int = 300) -> float:
    result = 1.0
    term = 1.0
    for n in range(1, max_terms + 1):
        term *= x / n
        result += term
        if abs(term) < tol * result:
            break
    return result


def _sinh_series(x: float, tol: float = 1e-15, max_terms: int = 300) -> float:
    result = x
    term = x
    x_sq = x * x
    for k in range(1, max_terms + 1):
        term *= x_sq / ((2 * k) * (2 * k + 1))
        result += term
        if abs(term) < tol * abs(result):
            break
    return result


def exp(x: Numeric, tol: float = 1e-15, max_terms: int = 300) -> float:
    _validate_numeric(x, "exp")
    x = float(x)

    if x == 0.0:
        return 1.0
    if x > _EXP_OVERFLOW_LIMIT:
        raise OverflowError(f"[exp] x={x} causes overflow.")
    if x < -_EXP_OVERFLOW_LIMIT:
        return 0.0

    if x < 0.0:
        return 1.0 / _exp_positive(-x, tol=tol, max_terms=max_terms)
    return _exp_positive(x, tol=tol, max_terms=max_terms)


def sinh(x: Numeric, tol: float = 1e-15, max_terms: int = 300) -> float:
    _validate_numeric(x, "sinh")
    x = float(x)

    if x == 0.0:
        return 0.0
    if abs(x) < 0.5:
        return _sinh_series(x, tol=tol, max_terms=max_terms)

    abs_x = abs(x)
    if abs_x > _EXP_OVERFLOW_LIMIT:
        raise OverflowError(f"[sinh] x={x} causes overflow.")

    e_pos = exp(abs_x, tol=tol, max_terms=max_terms)
    val = (e_pos - 1.0 / e_pos) / 2.0
    return -val if x < 0.0 else val


def cosh(x: Numeric, tol: float = 1e-15, max_terms: int = 300) -> float:
    _validate_numeric(x, "cosh")
    x = float(x)

    if x == 0.0:
        return 1.0

    abs_x = abs(x)
    if abs_x > _EXP_OVERFLOW_LIMIT:
        raise OverflowError(f"[cosh] x={x} causes overflow.")

    e_pos = exp(abs_x, tol=tol, max_terms=max_terms)
    return (e_pos + 1.0 / e_pos) / 2.0


def tanh(x: Numeric, tol: float = 1e-15, max_terms: int = 300) -> float:
    _validate_numeric(x, "tanh")
    x = float(x)

    if x == 0.0:
        return 0.0
    if x > _TANH_SATURATION_LIMIT:
        return 1.0
    if x < -_TANH_SATURATION_LIMIT:
        return -1.0
    if abs(x) < 0.5:
        return sinh(x, tol=tol, max_terms=max_terms) / cosh(x, tol=tol, max_terms=max_terms)

    abs_x = abs(x)
    e_pos = exp(abs_x, tol=tol, max_terms=max_terms)
    e_neg = 1.0 / e_pos
    val = (e_pos - e_neg) / (e_pos + e_neg)
    return -val if x < 0.0 else val


def coth(x: Numeric, tol: float = 1e-15, max_terms: int = 300) -> float:
    _validate_numeric(x, "coth")
    x = float(x)

    if x == 0.0:
        raise ZeroDivisionError("[coth] coth(0) is undefined.")
    if x > _TANH_SATURATION_LIMIT:
        return 1.0
    if x < -_TANH_SATURATION_LIMIT:
        return -1.0
    if abs(x) < 0.5:
        return cosh(x, tol=tol, max_terms=max_terms) / sinh(x, tol=tol, max_terms=max_terms)

    abs_x = abs(x)
    e_pos = exp(abs_x, tol=tol, max_terms=max_terms)
    e_neg = 1.0 / e_pos
    val = (e_pos + e_neg) / (e_pos - e_neg)
    return -val if x < 0.0 else val


def sech(x: Numeric, tol: float = 1e-15, max_terms: int = 300) -> float:
    _validate_numeric(x, "sech")
    x = float(x)

    if x == 0.0:
        return 1.0
    if abs(x) > _EXP_OVERFLOW_LIMIT:
        return 0.0

    return 1.0 / cosh(x, tol=tol, max_terms=max_terms)


def csch(x: Numeric, tol: float = 1e-15, max_terms: int = 300) -> float:
    _validate_numeric(x, "csch")
    x = float(x)

    if x == 0.0:
        raise ZeroDivisionError("[csch] csch(0) is undefined.")
    if abs(x) > _EXP_OVERFLOW_LIMIT:
        return 0.0 if x > 0.0 else -0.0

    return 1.0 / sinh(x, tol=tol, max_terms=max_terms)


__all__ = ["exp", "sinh", "cosh", "tanh", "coth", "sech", "csch"]
