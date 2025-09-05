def calculate(num1: float, num2: float) -> None:
    """
    Выполняет основные арифметические операции (+, -, *, /) над двумя числами.

    Args:
        num1 (float): Первое число.
        num2 (float): Второе число.

    Raises:
        ZeroDivisionError: Если происходит деление на ноль.
        ValueError: Если введены некорректные числовые значения.
        OverflowError: Если происходит переполнение числа.
        UnknownOperationError: Если введена неизвестная операция.

    Returns:
        None
    """

    circle = True
    while circle:
        try:
            operation: str = input(
                "Enter an operation (+, -, *, /) or 'exit' to quit: ")
            if operation == 'exit':
                print("Exiting the calculator. Goodbye!")
                break
            elif operation == '+':
                result: float = num1 + num2
                print(f"Result: {result}")
            elif operation == '-':
                result: float = num1 - num2
                print(f"Result: {result}")
            elif operation == '*':
                result: float = num1 * num2
                print(f"Result: {result}")
            elif operation == '/':
                result: float = num1 / num2
                print(f"Result: {result}")
            else:
                raise UnknownOperationError
        except ZeroDivisionError:
            print("Error: Division by zero is not allowed.")
            continue
        except ValueError:
            print("Error: Invalid input. Please enter numeric values.")
            continue
        except OverflowError:
            print("Error: Number too large (overflow).")
            continue
        except UnknownOperationError as e:
            print(f"Error: {e}")
            continue


class UnknownOperationError(Exception):
    """
    Исключение, выбрасываемое при попытке выполнить неизвестную операцию калькулятора.
    """

    def __init__(self, message: str = "Unknown operation. Please try again.") -> None:
        self.message: str = message
        super().__init__(self.message)

    def __str__(self) -> str:
        return f"UnknownOperationError: {self.message}"


def _operation(num1: float, num2: float, op: str) -> float:
    """Вспомогательная функция для тестирования операций калькулятора."""
    if op == '+':
        return num1 + num2
    elif op == '-':
        return num1 - num2
    elif op == '*':
        return num1 * num2
    elif op == '/':
        return num1 / num2
    else:
        raise UnknownOperationError


def test_calculate_operations() -> None:
    """Тесты для основных арифметических операций калькулятора."""
    assert _operation(2, 3, '+') == 5
    assert _operation(5, 3, '-') == 2
    assert _operation(4, 3, '*') == 12
    assert _operation(10, 2, '/') == 5
    try:
        _operation(1, 0, '/')
    except ZeroDivisionError:
        pass
    else:
        assert False, "ZeroDivisionError not raised"
    try:
        _operation(1, 1, '^')
    except UnknownOperationError:
        pass
    else:
        assert False, "UnknownOperationError not raised"
    print("All calculator tests passed.")


if __name__ == "__main__":
    first_number: float = float(input("Enter a number: "))
    second_number: float = float(input("Enter another number: "))
    calculate(first_number, second_number)
    if test_calculate_operations():
        print("All tests passed.")
