from __future__ import annotations

Matrix = list[list[int | float]]


def is_valid_matrix(matrix: object) -> bool:
    """Check whether input is a valid non-empty 2D numeric matrix."""
    if not isinstance(matrix, list) or len(matrix) == 0:
        return False
    if not all(isinstance(row, list) for row in matrix):
        return False
    cols = len(matrix[0])
    if cols == 0:
        return False
    for row in matrix:
        if len(row) != cols:
            return False
        if not all(isinstance(el, (int, float)) and not isinstance(el, bool) for el in row):
            return False
    return True


def validate_matrix(matrix: Matrix, require_square: bool = False) -> None:
    """Raise ValueError if matrix is invalid (or not square when required)."""
    if not is_valid_matrix(matrix):
        raise ValueError("Invalid matrix: must be a non-empty 2D list of numbers with equal row lengths.")
    if require_square and len(matrix) != len(matrix[0]):
        raise ValueError(f"Matrix must be square (N x N), got {len(matrix)} x {len(matrix[0])}.")


def get_dimensions(matrix: Matrix) -> tuple[int, int]:
    """Return (rows, cols) of a valid matrix."""
    validate_matrix(matrix)
    return len(matrix), len(matrix[0])


def print_matrix(matrix: Matrix) -> None:
    """Pretty-print a matrix to the console."""
    validate_matrix(matrix)
    rows, cols = len(matrix), len(matrix[0])
    width = max(len(str(element)) for row in matrix for element in row)
    print(f"Matrix ({rows} x {cols}):")
    for row in matrix:
        print("[ " + " ".join(f"{el:>{width}}" for el in row) + " ]")


__all__ = ["Matrix", "is_valid_matrix", "validate_matrix", "get_dimensions", "print_matrix"]
