def calculate_average(numbers: list[float]) -> float:
    """Return the arithmetic mean of numbers."""
    # Return 0.0 for an empty list to avoid ZeroDivisionError
    if not numbers:
        return 0.0
    return sum(numbers) / len(numbers)


if __name__ == "__main__":
    print(calculate_average([]))
