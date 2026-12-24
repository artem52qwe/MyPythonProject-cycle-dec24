def read_values():
    parts = input().split()
    values = [int(token) for token in parts]
    if not values:
        raise ValueError("Нет данных")
    return values


def process(values):
    """Число отрицательных."""
    return sum(x < 0 for x in values)


def display(value):
    print(value)


if __name__ == "__main__":
    try:
        display(process(read_values()))
    except (ValueError, EOFError):
        print("Ошибка ввода")
