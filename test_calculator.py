import sys
import os
import unittest

# The module filename has a space, so use importlib to import it.
import importlib.util

spec = importlib.util.spec_from_file_location(
    "simple_calculator",
    os.path.join(os.path.dirname(__file__), "Simple Calculator.py"),
)
calculator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(calculator)

add = calculator.add
sub = calculator.sub
multi = calculator.multi
divide = calculator.divide


class TestAdd(unittest.TestCase):
    def test_positive_numbers(self):
        self.assertEqual(add(2, 3), 5)

    def test_negative_numbers(self):
        self.assertEqual(add(-1, -1), -2)

    def test_mixed_sign(self):
        self.assertEqual(add(-1, 5), 4)

    def test_zeros(self):
        self.assertEqual(add(0, 0), 0)

    def test_floats(self):
        self.assertAlmostEqual(add(1.5, 2.3), 3.8)

    def test_large_numbers(self):
        self.assertEqual(add(1e10, 1e10), 2e10)

    def test_identity(self):
        self.assertEqual(add(7, 0), 7)
        self.assertEqual(add(0, 7), 7)


class TestSub(unittest.TestCase):
    def test_positive_numbers(self):
        self.assertEqual(sub(10, 3), 7)

    def test_negative_numbers(self):
        self.assertEqual(sub(-5, -3), -2)

    def test_mixed_sign(self):
        self.assertEqual(sub(-1, 5), -6)

    def test_zeros(self):
        self.assertEqual(sub(0, 0), 0)

    def test_floats(self):
        self.assertAlmostEqual(sub(5.5, 2.2), 3.3)

    def test_result_negative(self):
        self.assertEqual(sub(3, 10), -7)

    def test_identity(self):
        self.assertEqual(sub(7, 0), 7)

    def test_same_number(self):
        self.assertEqual(sub(42, 42), 0)


class TestMulti(unittest.TestCase):
    def test_positive_numbers(self):
        self.assertEqual(multi(4, 5), 20)

    def test_negative_numbers(self):
        self.assertEqual(multi(-3, -4), 12)

    def test_mixed_sign(self):
        self.assertEqual(multi(-2, 6), -12)

    def test_zero(self):
        self.assertEqual(multi(0, 100), 0)
        self.assertEqual(multi(100, 0), 0)

    def test_floats(self):
        self.assertAlmostEqual(multi(2.5, 4.0), 10.0)

    def test_identity(self):
        self.assertEqual(multi(7, 1), 7)
        self.assertEqual(multi(1, 7), 7)

    def test_large_numbers(self):
        self.assertEqual(multi(1000, 1000), 1000000)


class TestDivide(unittest.TestCase):
    def test_positive_numbers(self):
        self.assertEqual(divide(10, 2), 5)

    def test_negative_numbers(self):
        self.assertEqual(divide(-10, -2), 5)

    def test_mixed_sign(self):
        self.assertEqual(divide(-10, 2), -5)

    def test_float_result(self):
        self.assertAlmostEqual(divide(7, 2), 3.5)

    def test_floats(self):
        self.assertAlmostEqual(divide(5.5, 2.0), 2.75)

    def test_divide_by_one(self):
        self.assertEqual(divide(42, 1), 42)

    def test_divide_zero_numerator(self):
        self.assertEqual(divide(0, 5), 0)

    def test_divide_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            divide(10, 0)

    def test_large_numbers(self):
        self.assertEqual(divide(1e10, 1e5), 1e5)

    def test_small_result(self):
        self.assertAlmostEqual(divide(1, 3), 1 / 3)


if __name__ == "__main__":
    unittest.main()
