import unittest

from division_case import divide


class DivisionContractTests(unittest.TestCase):
    def test_integer(self):
        self.assertEqual(divide(8, 2), 4)

    def test_fraction(self):
        self.assertAlmostEqual(divide(7, 2), 3.5)

    def test_negative(self):
        self.assertEqual(divide(-6, 2), -3)

    def test_zero_numerator(self):
        self.assertEqual(divide(0, 5), 0)

    def test_zero_divisor(self):
        with self.assertRaises(ZeroDivisionError):
            divide(5, 0)

    def test_zero_over_zero(self):
        with self.assertRaises(ZeroDivisionError):
            divide(0, 0)
