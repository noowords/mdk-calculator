import unittest

from calculator import add, divide, power


class CalculatorTests(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)

    def test_power(self):
        self.assertEqual(power(2, 3), 8)

    def test_divide(self):
        self.assertAlmostEqual(divide(10, 2), 5)

    def test_zero(self):
        with self.assertRaises(ZeroDivisionError):
            divide(5, 0)

    def test_fraction(self):
        self.assertAlmostEqual(divide(7, 2), 3.5)
