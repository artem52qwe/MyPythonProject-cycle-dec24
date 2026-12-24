def read_values():
    parts = input().split()
    values = [int(token) for token in parts]
    if not values:
        raise ValueError("Нет данных")
    return values


def process(values):
    """Размах."""
    low = high = values[0]
    for item in values:
        low, high = min(item, low), max(item, high)
    return high - low


def display(value):
    print(value)


if __name__ == "__main__":
    try:
        display(process(read_values()))
    except (ValueError, EOFError):
        print("Ошибка ввода")
