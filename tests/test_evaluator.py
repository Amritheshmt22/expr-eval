import math
import unittest

from exprcalc import Calculator, CalcError, evaluate


class EvaluatorTests(unittest.TestCase):
    def test_precedence(self):
        self.assertEqual(evaluate("2 + 3 * 4"), 14)
        self.assertEqual(evaluate("(2 + 3) * 4"), 20)

    def test_power_is_right_associative(self):
        self.assertEqual(evaluate("2 ** 3 ** 2"), 512)

    def test_unary_minus(self):
        self.assertEqual(evaluate("-3 + 5"), 2)
        self.assertEqual(evaluate("2 * -3"), -6)
        self.assertEqual(evaluate("-2 ** 2"), -4)

    def test_functions_and_constants(self):
        self.assertEqual(evaluate("sqrt(16) + max(1, 7, 3)"), 11)
        self.assertAlmostEqual(evaluate("sin(pi / 2)"), 1.0)
        self.assertAlmostEqual(evaluate("e"), math.e)

    def test_variables_persist(self):
        c = Calculator()
        c.evaluate("x = 5")
        self.assertEqual(c.evaluate("x * 2"), 10)

    def test_division_and_modulo(self):
        self.assertEqual(evaluate("7 / 2"), 3.5)
        self.assertEqual(evaluate("7 % 4"), 3)

    def test_errors(self):
        for bad in ("1 / 0", "foo", "foo(1)", "2 +", "(1 + 2", "sqrt(-1)", "pi = 3", "1 2"):
            with self.assertRaises(CalcError, msg=bad):
                evaluate(bad)


if __name__ == "__main__":
    unittest.main()
