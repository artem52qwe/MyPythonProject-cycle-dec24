def read_values():
    parts = input().split()
    values = [int(token) for token in parts]
    if not values:
        raise ValueError("Нет данных")
    return values
