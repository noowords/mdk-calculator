import unittest

from calculator import add, subtract, multiply, divide, power, sqrt, calculate, main


class ArithmeticTests(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)

    def test_add_negative(self):
        self.assertEqual(add(-2, -3), -5)

    def test_subtract(self):
        self.assertEqual(subtract(3, 8), -5)

    def test_multiply(self):
        self.assertEqual(multiply(-4, 2), -8)

    def test_divide(self):
        self.assertAlmostEqual(divide(7, 2), 3.5)

    def test_zero_divisor(self):
        with self.assertRaises(ZeroDivisionError):
            divide(5, 0)

    def test_zero_numerator(self):
        self.assertEqual(divide(0, 5), 0)

    def test_power(self):
        self.assertEqual(power(2, 3), 8)

    def test_power_negative(self):
        self.assertAlmostEqual(power(2, -2), 0.25)

    def test_sqrt(self):
        self.assertEqual(sqrt(9), 3)

    def test_sqrt_negative(self):
        with self.assertRaises(ValueError):
            sqrt(-1)

    def test_dispatch_all(self):
        cases = [(2, '+', 3, 5), (2, '-', 3, -1), (2, '*', 3, 6),
                 (7, '/', 2, 3.5), (2, '**', 3, 8), (9, 'sqrt', None, 3)]
        for a, op, b, expected in cases:
            with self.subTest(op=op):
                self.assertAlmostEqual(calculate(a, op, b), expected)

    def test_dispatch_unknown(self):
        with self.assertRaises(ValueError):
            calculate(2, '?', 3)


class ConsoleTests(unittest.TestCase):
    def session(self, entries):
        iterator = iter(entries)
        output = []

        def read(prompt):
            return next(iterator)

        main(read, output.append)
        return output

    def test_exit(self):
        self.assertEqual(self.session(['exit']), [])

    def test_add_result(self):
        self.assertEqual(self.session(['+', '2', '3', 'exit']), ['Результат: 5.0'])

    def test_whitespace(self):
        self.assertEqual(self.session([' + ', '2', '3', ' exit ']), ['Результат: 5.0'])

    def test_zero_error(self):
        self.assertEqual(self.session(['/', '5', '0', 'exit']), ['Ошибка: деление на ноль'])

    def test_invalid_number(self):
        output = self.session(['+', 'text', 'exit'])
        self.assertTrue(output[0].startswith('Ошибка:'))

    def test_unknown_operation(self):
        self.assertEqual(self.session(['?', 'exit']), ['Ошибка: неизвестная операция'])

    def test_empty_history(self):
        self.assertEqual(self.session(['history', 'exit']), ['История пуста'])

    def test_history(self):
        output = self.session(['+', '2', '3', 'history', 'exit'])
        self.assertEqual(output[-1], '2.0 + 3.0 = 5.0')

    def test_clear(self):
        output = self.session(['+', '2', '3', 'clear', 'history', 'exit'])
        self.assertEqual(output[-2:], ['История очищена', 'История пуста'])

    def test_sqrt_console(self):
        self.assertEqual(self.session(['sqrt', '9', 'exit']), ['Результат: 3.0'])

    def test_negative_sqrt_not_recorded(self):
        output = self.session(['sqrt', '-1', 'history', 'exit'])
        self.assertTrue(output[0].startswith('Ошибка:'))
        self.assertEqual(output[-1], 'История пуста')

    def test_eof(self):
        def read(prompt):
            raise EOFError
        main(read, lambda text: self.fail('Unexpected output'))

    def test_keyboard_interrupt(self):
        def read(prompt):
            raise KeyboardInterrupt
        main(read, lambda text: self.fail('Unexpected output'))

    def test_after_error_session_continues(self):
        output = self.session(['/', '5', '0', '+', '2', '3', 'exit'])
        self.assertEqual(output[-1], 'Результат: 5.0')
