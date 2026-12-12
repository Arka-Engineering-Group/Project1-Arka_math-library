from __future__ import annotations
from ..matrices.matrix_validation import Matrix, validate_matrix
from ..matrices.determinant import determinant


def cramer_solve(A: Matrix, b: list[int | float]) -> list[float]:
    """Solve linear system A*x = b using Cramer's rule."""
    validate_matrix(A, require_square=True)
    n = len(A)
    if len(b) != n:
        raise ValueError("Length of vector b must match the dimension of square matrix A.")

    det_a = determinant(A)
    if abs(det_a) < 1e-12:
        raise ValueError("System has no unique solution (determinant of A is zero).")

    solutions: list[float] = []
    for col in range(n):
        modified = [row[:] for row in A]
        for row in range(n):
            modified[row][col] = b[row]
        solutions.append(determinant(modified) / det_a)
    return solutions


__all__ = ["cramer_solve"]
