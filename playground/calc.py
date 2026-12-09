def add(a, b):
    return a + b

def multiply(a, b):
    return a * b

def mean(values):
    """Calculate the mean (average) of a list of numbers."""
    if not values:
        raise ValueError("Cannot calculate mean of empty list")
    return sum(values) / len(values)