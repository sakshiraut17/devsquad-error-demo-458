def calculate_average(numbers: list[float]) -> float:
    """Return the arithmetic mean of numbers."""
    # BUG: Raises ZeroDivisionError when numbers is empty
    return sum(numbers) / len(numbers)


if __name__ == "__main__":
    print(calculate_average([]))
