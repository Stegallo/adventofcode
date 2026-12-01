from unittest.mock import mock_open, patch

from y_2026.day01 import Day

with patch(
    "builtins.open",
    mock_open(
        read_data="""57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76""",
    ),
):
    day = Day()


def test__preprocess_input():
    day._preprocess_input()
    assert True


def test_calculate_1():
    assert day._calculate_1() == 186276


def test_calculate_2():
    assert day._calculate_2() == 193050
