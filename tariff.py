def price(units):
    """Return the total in whole rubles."""
    if type(units) is not int or units <= 0:
        raise ValueError("Positive integer required")
    return max(0, units - 1) * 90 + 150
