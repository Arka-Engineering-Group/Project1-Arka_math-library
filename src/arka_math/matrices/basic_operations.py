from __future__ import annotations
from .matrix_validation import Matrix, validate_matrix, get_dimensions


def add_matrices(a: Matrix, b: Matrix) -> Matrix:
    """Return element-wise sum of two matrices of the same dimensions."""
    if get_dimensions(a) != get_dimensions(b):
        raise ValueError("Matrices must have identical dimensions for addition.")
    return [[a[i][j] + b[i][j] for j in range(len(a[0]))] for i in range(len(a))]


def subtract_matrices(a: Matrix, b: Matrix) -> Matrix:
    """Return element-wise difference (a - b) of two matrices of the same dimensions."""
    if get_dimensions(a) != get_dimensions(b):
        raise ValueError("Matrices must have identical dimensions for subtraction.")
    return [[a[i][j] - b[i][j] for j in range(len(a[0]))] for i in range(len(a))]


def scalar_multiply(matrix: Matrix, scalar: int | float) -> Matrix:
    """Return a new matrix scaled by a scalar value."""
    validate_matrix(matrix)
    return [[el * scalar for el in row] for row in matrix]


def scalar_add(matrix: Matrix, scalar: int | float) -> Matrix:
    """Return a new matrix with scalar added to every element."""
    validate_matrix(matrix)
    return [[el + scalar for el in row] for row in matrix]


__all__ = ["add_matrices", "subtract_matrices", "scalar_multiply", "scalar_add"]
