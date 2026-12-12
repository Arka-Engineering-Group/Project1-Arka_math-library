import math
import unittest
import arka_math
from arka_math import trigonometry, matrices, equations, derivatives, integrals


class TestArkaMath(unittest.TestCase):
    def test_trigonometry(self):
        self.assertAlmostEqual(trigonometry.degree_to_radian(180), math.pi, places=10)
        self.assertAlmostEqual(trigonometry.radian_to_degree(math.pi), 180.0, places=10)
        self.assertAlmostEqual(trigonometry.sin(math.pi / 6), 0.5, places=10)
        self.assertAlmostEqual(trigonometry.cos(math.pi / 3), 0.5, places=10)
        self.assertAlmostEqual(trigonometry.sin(100.0), math.sin(100.0), places=10)
        self.assertAlmostEqual(trigonometry.tan(math.pi / 4), 1.0, places=10)
        with self.assertRaises(ZeroDivisionError):
            trigonometry.tan(math.pi / 2)
        self.assertAlmostEqual(trigonometry.arcsin(0.5), math.asin(0.5), places=10)
        self.assertAlmostEqual(trigonometry.arcsin(0.95), math.asin(0.95), places=10)
        self.assertAlmostEqual(trigonometry.arccos(0.5), math.acos(0.5), places=10)
        self.assertAlmostEqual(trigonometry.arctan(2.5), math.atan(2.5), places=10)
        self.assertAlmostEqual(trigonometry.sinh(1.5), math.sinh(1.5), places=10)
        self.assertAlmostEqual(trigonometry.cosh(1.5), math.cosh(1.5), places=10)
        self.assertAlmostEqual(trigonometry.tanh(1.5), math.tanh(1.5), places=10)

    def test_matrices(self):
        A = [[1, 2], [3, 4]]
        B = [[5, 6], [7, 8]]
        self.assertTrue(matrices.is_valid_matrix(A))
        self.assertEqual(matrices.get_dimensions(A), (2, 2))
        self.assertEqual(matrices.add_matrices(A, B), [[6, 8], [10, 12]])
        self.assertEqual(matrices.subtract_matrices(B, A), [[4, 4], [4, 4]])
        self.assertEqual(matrices.scalar_multiply(A, 2), [[2, 4], [6, 8]])
        self.assertEqual(A, [[1, 2], [3, 4]])  # ensure not mutated
        self.assertEqual(matrices.transpose([[1, 2, 3], [4, 5, 6]]), [[1, 4], [2, 5], [3, 6]])
        self.assertEqual(matrices.multiply_matrices(A, B), [[19, 22], [43, 50]])
        self.assertEqual(matrices.determinant(A), -2)

    def test_equations(self):
        self.assertAlmostEqual(equations.solve_linear(2, -4), 2.0)
        self.assertEqual(equations.solve_quadratic(1, -3, 2), (2.0, 1.0))
        self.assertEqual(equations.solve_quadratic(1, 0, 1), (1j, -1j))
        root_b = equations.bisection(lambda x: x**3 - x - 2, 1.0, 2.0, tol=1e-7)
        self.assertAlmostEqual(root_b, 1.5213797, places=5)
        root_n, _ = equations.newton_raphson(lambda x: x**2 - 2, 1.0)
        self.assertAlmostEqual(root_n, math.sqrt(2), places=6)
        sol = equations.cramer_solve([[2, 1], [1, -1]], [5, 1])
        self.assertAlmostEqual(sol[0], 2.0, places=10)
        self.assertAlmostEqual(sol[1], 1.0, places=10)

    def test_derivatives(self):
        f = lambda x: x**3
        self.assertAlmostEqual(derivatives.derivative_central(f, 2.0), 12.0, places=6)
        self.assertAlmostEqual(derivatives.second_derivative(f, 2.0), 12.0, places=4)
        self.assertAlmostEqual(derivatives.third_derivative(f, 2.0), 6.0, places=3)
        g = lambda x, y: x**2 * y + y**3
        grad = derivatives.gradient(g, [2.0, 3.0])
        self.assertAlmostEqual(grad[0], 12.0, places=5)
        self.assertAlmostEqual(grad[1], 31.0, places=5)
        ext = derivatives.find_local_extrema(lambda x: x**3 - 3 * x, -3, 3)
        self.assertEqual(len(ext), 2)
        self.assertEqual(ext[0][2], "Local Maximum")
        self.assertEqual(ext[1][2], "Local Minimum")

    def test_integrals(self):
        f = lambda x: x**2
        self.assertAlmostEqual(integrals.mid_riemann(f, 0, 1, 1000), 1 / 3, places=5)
        self.assertAlmostEqual(integrals.trapezoid(f, 0, 1, 1000), 1 / 3, places=5)
        self.assertAlmostEqual(integrals.simpson(f, 0, 1, 100), 1 / 3, places=8)
        vol = integrals.double_integral(lambda x, y: x * y, 0, 2, 0, 3, nx=100, ny=100)
        self.assertAlmostEqual(vol, 9.0, places=3)


if __name__ == "__main__":
    unittest.main()
