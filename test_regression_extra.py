import unittest

from division_case import divide
from calculator import sqrt


class RegressionBoundaryTests(unittest.TestCase):
    def test_negative_zero(self):
        with self.assertRaises(ZeroDivisionError):
            divide(5, -0.0)

    def test_negative_zero_over_zero(self):
        with self.assertRaises(ZeroDivisionError):
            divide(-0.0, -0.0)

    def test_square_root_negative_zero(self):
        self.assertEqual(sqrt(-0.0), 0.0)
