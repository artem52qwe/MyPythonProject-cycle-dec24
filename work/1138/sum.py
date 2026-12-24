from decimal import Decimal, InvalidOperation


def calculate_sum(a, b):
    """Сложить два введённых числа."""
    return a + b


if __name__ == "__main__":
    try:
        # Читаем по одному числу в строке.
        x, y = Decimal(input()), Decimal(input())
        if not (x.is_finite() and y.is_finite()):
            raise ValueError
        print("Сумма:", calculate_sum(x, y))
    except (ValueError, InvalidOperation):
        print("Ошибка")
