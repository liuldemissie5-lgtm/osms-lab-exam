def add(a: float, b: float) -> float:
    """Return the sum of a and b, rounded to avoid float precision drift."""
    return round(a + b, 10)


def subtract(a: float, b: float) -> float:
    """Return the difference of a minus b."""
    return a - b

