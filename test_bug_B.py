from bug3_logic import find_max


def test_find_max_when_largest_is_first():
    assert find_max([30, 20, 10]) == 30


def test_find_max_when_largest_is_in_middle():
    assert find_max([10, 30, 20]) == 30


def test_find_max_when_largest_is_last():
    assert find_max([10, 20, 30]) == 30


def test_find_max_with_negative_scores():
    assert find_max([-8, -3, -12]) == -3


def test_find_max_with_single_score():
    assert find_max([42]) == 42