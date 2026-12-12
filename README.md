![Arka Math Library](image/Project_1.jpg)

# 🧮 Arka_math — Modular Pure-Python Mathematics Library

[![PyPI version](https://img.shields.io/pypi/v/arka-math.svg?color=blue)](https://pypi.org/project/arka-math/)
[![Python Versions](https://img.shields.io/pypi/pyversions/arka-math.svg)](https://pypi.org/project/arka-math/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)
[![Dependencies](https://img.shields.io/badge/dependencies-none%20(Pure%20Python)-brightgreen.svg)](https://pypi.org/project/arka-math/)

**`arka-math`** is a modular, lightweight mathematics, linear algebra, and numerical analysis library for Python. Built with a **Functional Programming** approach and **zero external dependencies (Pure Python)**, it was developed by the **Arka Engineering Group** across five specialized engineering teams.

---

## ✨ Key Features

* **Zero External Dependencies:** Every numerical algorithm, series expansion, and matrix operation is implemented from scratch in pure Python.
* **Modular `src-layout` Architecture:** Cleanly organized into five specialized subpackages (`trigonometry`, `matrices`, `equations`, `derivatives`, and `integrals`).
* **Numerical Stability & Input Validation:** Includes angle reduction to $[-\pi, \pi]$, overflow protection, strict domain checks, and standard Python exceptions (`ValueError`, `TypeError`, `ZeroDivisionError`).
* **Built-in CLI & Inspection:** Verify installation and view package documentation directly from the terminal using `arka-math` or inside Python via `arka_math.info()`.

---

## 👥 Contributors & License

Developed by **Arka Engineering Group** ([GitHub Organization](https://github.com/Arka-Engineering-Group)):

* **Project Architecture, Integration & Packaging:** Erfan Rashidi
* **Trigonometry Team:** Amirreza Sistani, Hadi Firouzjaei, Erfan Rashidi, Mohsen Kakooei
* **Matrices Team:** Artin Azari, Hadi Firouzjaei, Erfan Rashidi, Farzaneh Aghighi
* **Equations Team:** Sorena Emadi, Saba Darvish, Hadi Firouzjaei, Erfan Rashidi
* **Derivatives Team:** Dina Kianfar, Erfan Rashidi, Amirreza Khatir, Saleh Shakibi
* **Integrals Team:** Mohammad Irani, Sorena Emadi, Amir Soleymani, Hadi Firouzjaei

## 📦 Installation

### Install from PyPI
```bash
pip install arka-math
```

### Install from Source (Development)
```bash
git clone [https://github.com/Arka-Engineering-Group/Project1-Arka_math-library.git](https://github.com/Arka-Engineering-Group/Project1-Arka_math-library.git)
cd Project1-Arka_math-library
pip install -e .
```

### Verify Installation
Run the built-in CLI command in your terminal to confirm the package is active and inspect available modules:
```bash
arka-math
```
Or inside a Python session:
```python
import arka_math
arka_math.info()
```

---

## 🚀 Quick Start

```python
from arka_math import trigonometry, matrices, equations, derivatives, integrals

# 1. Trigonometry & Hyperbolic Functions
rad = trigonometry.degree_to_radian(30)
print("sin(30 deg) =", trigonometry.sin(rad))        # 0.5
print("arcsin(0.5) =", trigonometry.arcsin(0.5))    # ~0.5236
print("sinh(1) =", trigonometry.sinh(1))            # ~1.1752

# 2. Matrices & Linear Algebra
A = [[1, 2], [3, 4]]
B = [[5, 6], [7, 8]]
print("A + B =", matrices.add_matrices(A, B))
print("A @ B =", matrices.multiply_matrices(A, B))
print("A^T =", matrices.transpose(A))
print("det(A) =", matrices.determinant(A))          # -2

# 3. Equation Solving & Linear Systems
print("2x - 4 = 0 -> x =", equations.solve_linear(2, -4))
print("x^2 + 1 = 0 ->", equations.solve_quadratic(1, 0, 1))  # (1j, -1j)
print("Bisection:", equations.bisection(lambda x: x**3 - x - 2, 1, 2))
print("Newton-Raphson:", equations.newton_raphson(lambda x: x**2 - 2, x0=1.0))
print("Cramer's Rule:", equations.cramer_solve([[2, 1], [1, -1]], [5, 1]))

# 4. Numerical Differentiation, Gradients & Extrema
f = lambda x: x**3 - 3*x
print("f'(2) =", derivatives.derivative_central(f, 2))
print("f''(2) =", derivatives.second_derivative(f, 2))
print("Local Extrema:", derivatives.find_local_extrema(f, -3, 3))
print("Tangent Line:", derivatives.tangent_line_equation(f, 2))

g = lambda x, y: x**2 * y + y**3
print("Gradient at (2, 3):", derivatives.gradient(g, [2.0, 3.0]))

# 5. Numerical Integration (Single & Double)
print("Midpoint Riemann:", integrals.mid_riemann(lambda x: x**2, 0, 1, n=1000))
print("Trapezoidal:", integrals.trapezoid(lambda x: x**2, 0, 1, n=1000))
print("Simpson's 1/3:", integrals.simpson(lambda x: x**2, 0, 1, n=100))
print("Double Integral:", integrals.double_integral(lambda x, y: x * y, 0, 2, 0, 3))
```

---

## 🧩 Modules & Team Contributions

### 1️⃣ Group 1: Trigonometry (`arka_math.trigonometry`)
Numerical computation of circular, inverse, and hyperbolic functions using Taylor and Maclaurin series expansions with automatic angle reduction.

| Module | Functions & Constants | Description | Contributor |
| :--- | :--- | :--- | :--- |
| `basic_trig.py` | `PI`, `degree_to_radian`, `radian_to_degree`, `sin`, `cos` | Angle unit conversions and Taylor-series sine & cosine | [Amirreza Sistani](https://github.com/amirrezasistani) |
| `secondary_trig.py` | `tan`, `cot`, `sec`, `csc` | Secondary trigonometric functions with asymptote zero-division handling | [Hadi Firouzjaei](https://github.com/HadiFz) |
| `inverse_trig.py` | `arcsin`, `arccos`, `arctan` | Inverse trigonometric functions with domain validation and fast series convergence | [Erfan Rashidi](https://github.com/ER26-ART) |
| `hyperbolic.py` | `exp`, `sinh`, `cosh`, `tanh`, `coth`, `sech`, `csch` | Exponential ($e^x$) and hyperbolic functions with overflow protection | [Mohsen Kakooei](https://github.com/MohsenKakooei7) |

---

### 2️⃣ Group 2: Matrices (`arka_math.matrices`)
Linear algebra operations on 2D nested lists (`list[list[float]]`) without mutating input matrices in place.

| Module | Functions | Description | Contributor |
| :--- | :--- | :--- | :--- |
| `matrix_validation.py` | `is_valid_matrix`, `validate_matrix`, `get_dimensions`, `print_matrix` | Structural validation, dimension extraction, and formatted console printing | [Artin Azari](https://github.com/Arrtinn) |
| `basic_operations.py` | `add_matrices`, `subtract_matrices`, `scalar_multiply`, `scalar_add` | Element-wise matrix addition/subtraction and scalar operations | [Hadi Firouzjaei](https://github.com/HadiFz) |
| `multiply_transpose.py` | `transpose`, `multiply_matrices` | Matrix transposition and row-by-column matrix multiplication ($A \times B$) | [Erfan Rashidi](https://github.com/ER26-ART) |
| `determinant.py` | `get_minor`, `determinant` | Minor matrix extraction and recursive $N \times N$ determinant calculation | [Farzaneh Aghighi](https://Github.com/FarzanehAghighi) |

---

### 3️⃣ Group 3: Equation Solving (`arka_math.equations`)
Analytical and numerical root-finding algorithms for algebraic equations, nonlinear functions, and linear systems.

| Module | Functions | Description | Contributor |
| :--- | :--- | :--- | :--- |
| `analytic_equations.py` | `solve_linear`, `solve_quadratic` | Exact solvers for linear and quadratic equations (including `complex` roots) | [Sorena Emadi](https://github.com/SorenaEmadi) |
| `newton_raphson.py` | `newton_raphson` | Iterative root-finding using analytical or automatic numerical derivatives | [Saba Darvish](https://github.com/waitinginthewings) |
| `bisection.py` | `bisection` | Bracketing root-finding over $[a, b]$ using the bisection algorithm | [Hadi Firouzjaei](https://github.com/HadiFz) |
| `linear_systems.py` | `cramer_solve` | Solving square linear systems $Ax = b$ via Cramer's Rule | [Erfan Rashidi](https://github.com/ER26-ART) |

---

### 4️⃣ Group 4: Derivatives (`arka_math.derivatives`)
Numerical differentiation based on finite-difference approximations and function behavior analysis.

| Module | Functions | Description | Contributor |
| :--- | :--- | :--- | :--- |
| `first_derivative.py` | `derivative_forward`, `derivative_backward`, `derivative_central`, `tangent_slope` | First-order derivatives via forward, backward, and central differences | [Dina Kianfar](https://github.com/dinnakianfrr) |
| `higher_derivatives.py` | `second_derivative`, `third_derivative` | Second- and third-order numerical derivatives for concavity and inflection analysis | [Erfan Rashidi](https://github.com/ER26-ART) |
| `partial_gradient.py` | `partial_derivative`, `gradient` | Partial derivatives and gradient vectors for multivariable functions | [Amirreza Khatir](https://github.com/amir3141) |
| `derivative_application.py` | `derivative`, `find_local_extrema`, `tangent_line_equation` | Local maxima/minima detection on $[a, b]$ and tangent line equation generation | [Saleh Shakibi](https://github.com/SalehSh1632) |

---

### 5️⃣ Group 5: Integrals (`arka_math.integrals`)
Numerical integration methods for single-variable and two-variable functions over bounded intervals.

| Module | Functions | Description | Contributor |
| :--- | :--- | :--- | :--- |
| `riemann.py` | `left_riemann`, `right_riemann`, `mid_riemann` | Definite integral approximation using left, right, and midpoint Riemann sums | [Mohammad Irani](https://github.com/mohammadirani07) |
| `trapezoid.py` | `trapezoid` | Numerical integration using the composite trapezoidal rule | [Sorena Emadi](https://github.com/SorenaEmadi) |
| `simpson.py` | `simpson` | High-accuracy definite integration using Simpson's 1/3 rule | [Amir Soleymani](https://github.com/soleymaniamir-3) |
| `double_integral.py` | `double_integral` | Double integration of $f(x, y)$ over $[x_{\min}, x_{\max}] \times [y_{\min}, y_{\max}]$ | [Hadi Firouzjaei](https://github.com/HadiFz) |
---

## 📂 Project Structure

```text
Project1-Arka_math-library/
├── pyproject.toml
├── README.md
├── LICENSE
├── .gitignore
├── image/
│   └── Project_1.jpg
├── src/
│   └── arka_math/
│       ├── __init__.py
│       ├── cli.py
│       ├── trigonometry/
│       │   ├── __init__.py
│       │   ├── basic_trig.py
│       │   ├── secondary_trig.py
│       │   ├── inverse_trig.py
│       │   └── hyperbolic.py
│       ├── matrices/
│       │   ├── __init__.py
│       │   ├── matrix_validation.py
│       │   ├── basic_operations.py
│       │   ├── multiply_transpose.py
│       │   └── determinant.py
│       ├── equations/
│       │   ├── __init__.py
│       │   ├── analytic_equations.py
│       │   ├── bisection.py
│       │   ├── newton_raphson.py
│       │   └── linear_systems.py
│       ├── derivatives/
│       │   ├── __init__.py
│       │   ├── first_derivative.py
│       │   ├── higher_derivatives.py
│       │   ├── partial_gradient.py
│       │   └── derivative_application.py
│       └── integrals/
│           ├── __init__.py
│           ├── riemann.py
│           ├── trapezoid.py
│           ├── simpson.py
│           └── double_integral.py
└── tests/
    └── test_arka_math.py
```

---

## 🧪 Running Unit Tests

To run the full unit test suite across all five subpackages:

```bash
python -m unittest discover -s tests -v
```

---


This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.