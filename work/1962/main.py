def read_values():
    parts = input().split()
    values = [int(token) for token in parts]
    if not values:
        raise ValueError("Нет данных")
    return values


def process(values):
    """Сумма модулей."""
    return sum(map(abs, values))


def display(value):
    print(value)
    with open("results.txt", "w", encoding="utf-8") as file:
        file.write(str(value))


if __name__ == "__main__":
    try:
        display(process(read_values()))
    except (ValueError, EOFError):
        print("Ошибка ввода")
