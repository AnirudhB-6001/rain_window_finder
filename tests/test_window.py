from rain_window_finder.window import find_best_window


def test_clear_winning_window():
    probabilities = [80, 20, 10, 15, 90, 40]
    assert find_best_window(probabilities, 30) == (1, 4)


def test_equal_length_tie_chooses_earliest():
    probabilities = [20, 10, 90, 30, 25]
    assert find_best_window(probabilities, 30) == (0, 2)


def test_no_qualifying_window():
    probabilities = [80, 90, 70]
    assert find_best_window(probabilities, 30) is None