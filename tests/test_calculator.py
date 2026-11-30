"""Unit tests for Abaculus (calculator.py).

Run from the project's root folder with:
    python -m unittest -v
"""

import unittest

from calculator import calculate, CalculatorError


class TestBasicArithmetic(unittest.TestCase):
    def test_addition(self):
        self.assertEqual(calculate("2 + 3"), 5)

    def test_subtraction(self):
        self.assertEqual(calculate("10 - 4"), 6)

    def test_multiplication(self):
        self.assertEqual(calculate("6 * 7"), 42)

    def test_division(self):
        self.assertEqual(calculate("10 / 4"), 2.5)

    def test_modulo(self):
        self.assertEqual(calculate("7 % 3"), 1)

    def test_decimals(self):
        self.assertAlmostEqual(calculate("0.1 + 0.2"), 0.3)


class TestPrecedence(unittest.TestCase):
    def test_multiplication_before_addition(self):
        self.assertEqual(calculate("2 + 3 * 4"), 14)

    def test_parentheses_change_order(self):
        self.assertEqual(calculate("(2 + 3) * 4"), 20)

    def test_exponent(self):
        self.assertEqual(calculate("2 ** 10"), 1024)

    def test_exponent_before_multiplication(self):
        self.assertEqual(calculate("2 * 3 ** 2"), 18)

    def test_nested_parentheses(self):
        self.assertEqual(calculate("((1 + 2) * (3 + 4))"), 21)


class TestNegativeNumbers(unittest.TestCase):
    def test_leading_minus(self):
        self.assertEqual(calculate("-5 + 2"), -3)

    def test_double_negative(self):
        self.assertEqual(calculate("--5"), 5)


class TestErrors(unittest.TestCase):
    def test_division_by_zero(self):
        with self.assertRaises(CalculatorError):
            calculate("10 / 0")

    def test_empty_expression(self):
        with self.assertRaises(CalculatorError):
            calculate("")

    def test_incomplete_expression(self):
        with self.assertRaises(CalculatorError):
            calculate("2 +")

    def test_function_calls_rejected(self):
        with self.assertRaises(CalculatorError):
            calculate("abs(3)")

    def test_text_rejected(self):
        with self.assertRaises(CalculatorError):
            calculate("'hello'")

    def test_dangerous_code_rejected(self):
        with self.assertRaises(CalculatorError):
            calculate("__import__('os')")

    def test_huge_exponent_rejected(self):
        with self.assertRaises(CalculatorError):
            calculate("9 ** 99999")


if __name__ == "__main__":
    unittest.main()
