from __future__ import annotations
from .matrix_validation import Matrix, get_dimensions


def transpose(matrix: Matrix) -> Matrix:
    """Return the transpose of a matrix."""
    rows, cols = get_dimensions(matrix)
    return [[matrix[i][j] for i in range(rows)] for j in range(cols)]


def multiply_matrices(a: Matrix, b: Matrix) -> Matrix:
    """Return the matrix product A @ B."""
    rows_a, cols_a = get_dimensions(a)
    rows_b, cols_b = get_dimensions(b)
    if cols_a != rows_b:
        raise ValueError(
            f"Incompatible dimensions for multiplication: ({rows_a}x{cols_a}) and ({rows_b}x{cols_b})."
        )
    return [
        [sum(a[i][k] * b[k][j] for k in range(cols_a)) for j in range(cols_b)]
        for i in range(rows_a)
    ]


__all__ = ["transpose", "multiply_matrices"]
