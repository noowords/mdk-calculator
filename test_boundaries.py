import unittest

from calculator import divide, sqrt


class AdditionalBoundaryTests(unittest.TestCase):
    def test_negative_zero_divisor(self):
        with self.assertRaises(ZeroDivisionError):
            divide(5, -0.0)

    def test_zero_root(self):
        self.assertEqual(sqrt(0), 0)
