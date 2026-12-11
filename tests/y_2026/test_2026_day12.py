from unittest.mock import mock_open, patch

from y_2026.day12 import Day

with patch(
    "builtins.open",
    mock_open(read_data="placeholder"),
):
    day = Day()


def test__preprocess_input():
    day._preprocess_input()
    assert True


def test_calculate_1():
    assert day._calculate_1() == 0


def test_calculate_2():
    assert day._calculate_2() == 0
