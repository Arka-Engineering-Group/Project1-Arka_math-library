from . import __version__

INFO_TEXT = f"""
==================================================
   Arka Math Library (arka-math) - v{__version__}
   Developed by Arka Engineering Group
==================================================

Status: Active and ready to use!

Available Modules:
  1. arka_math.trigonometry  -> sin, cos, tan, arcsin, sinh, ...
  2. arka_math.matrices      -> add, multiply, transpose, determinant, ...
  3. arka_math.equations     -> solve_linear, solve_quadratic, bisection, newton_raphson, cramer_solve
  4. arka_math.derivatives   -> derivative_central, second_derivative, gradient, find_local_extrema, ...
  5. arka_math.integrals     -> left_riemann, trapezoid, simpson, double_integral

Quick Example:
  >>> import arka_math
  >>> arka_math.matrices.determinant([[1, 2], [3, 4]])
  -2

GitHub: https://github.com/Arka-Engineering-Group/Project1-Arka_math-library
PyPI:   https://pypi.org/project/arka-math/
==================================================
"""


def main() -> None:
    print(INFO_TEXT.strip())


if __name__ == "__main__":
    main()