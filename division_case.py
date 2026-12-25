"""Isolated teaching example: not used by the working calculator."""


def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("division by zero")
    return a / b
