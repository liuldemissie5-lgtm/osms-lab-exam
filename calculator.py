def add(a: float, b: float) -> float:
    """Return the sum of two numeric values a and b, rounded to avoid float precision drift."""
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Inputs must be int or float")
    return round(a + b, 10)


def subtract(a: float, b: float) -> float:
    """Return the difference of a minus b."""
    return a - b
