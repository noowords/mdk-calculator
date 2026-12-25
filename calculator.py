"""Console calculator: arithmetic functions and a small interactive session."""


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    return a / b


def power(a, b):
    return a ** b


# EXTRA_FUNCTIONS

def calculate(a, operation, b=None):
    if operation == "+":
        return add(a, b)
    if operation == "-":
        return subtract(a, b)
    if operation == "*":
        return multiply(a, b)
    if operation == "/":
        return divide(a, b)
    if operation == "**":
        return power(a, b)
    # EXTRA_DISPATCH
    raise ValueError("Неизвестная операция")


def main(input_fn=input, output_fn=print):
    # STATE
    while True:
        try:
            operation = input_fn("Операция (+, -, *, /) или exit: ").strip()
            if operation == "exit":
                return
            # COMMANDS
            if operation not in ("+", "-", "*", "/", "**"):
                output_fn("Ошибка: неизвестная операция")
                continue
            a = float(input_fn("Первое число: "))
            b = float(input_fn("Второе число: "))
            result = calculate(a, operation, b)
            output_fn(f"Результат: {result}")
            # RECORD
        except (EOFError, KeyboardInterrupt):
            return
        except ZeroDivisionError:
            output_fn("Ошибка: деление на ноль")
        except ValueError:
            output_fn("Ошибка: нужно ввести число")
        # HANDLERS


if __name__ == "__main__":  # pragma: no cover
    main()
