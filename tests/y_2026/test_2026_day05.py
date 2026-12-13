from unittest.mock import mock_open, patch

from y_2026.day05 import Day

EXAMPLE = "[9] [*9] [/2] [1->9] [oct] [bksp]"


def _day(buttons: str) -> Day:
    with patch("builtins.open", mock_open(read_data=buttons)):
        return Day()


def test_calculate_1():
    assert _day(EXAMPLE)._calculate_1() == 4268


def test_calculate_2():
    assert _day(EXAMPLE)._calculate_2() == 35332647
