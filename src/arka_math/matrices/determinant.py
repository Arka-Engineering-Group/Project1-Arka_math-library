from __future__ import annotations
from .matrix_validation import Matrix, validate_matrix


def get_minor(matrix: Matrix, row: int, col: int) -> Matrix:
    """Return the minor matrix after removing the given row and column."""
    validate_matrix(matrix, require_square=True)
    n = len(matrix)
    if not (0 <= row < n) or not (0 <= col < n):
        raise IndexError("Row or column index out of range.")
    return [
        [matrix[i][j] for j in range(n) if j != col]
        for i in range(n) if i != row
    ]


def determinant(matrix: Matrix) -> int | float:
    """Compute the determinant of an N x N matrix recursively."""
    validate_matrix(matrix, require_square=True)
    n = len(matrix)
    if n == 1:
        return matrix[0][0]
    if n == 2:
        return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]

    det = 0
    for col in range(n):
        sign = -1 if col % 2 else 1
        det += sign * matrix[0][col] * determinant(get_minor(matrix, 0, col))
    return det


__all__ = ["get_minor", "determinant"]
