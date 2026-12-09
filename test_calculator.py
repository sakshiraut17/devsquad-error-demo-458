from calculator import calculate_average


def test_calculate_average_non_empty():
    assert calculate_average([10, 20, 30]) == 20.0


def test_calculate_average_empty_list():
    assert calculate_average([]) == 0.0
