from unittest.mock import mock_open, patch

import pytest

from y_2026.day02 import Day


def _day(program: str) -> Day:
    with patch("builtins.open", mock_open(read_data=program)):
        return Day()


@pytest.mark.parametrize(
    ("program", "expected"),
    [
        ("obbvb", 16),
        ("roygbv", 11),
        ("vbgyor", 30),
        ("vvvvvv", 35),
        ("rybryb", 16),
    ],
)
def test_calculate_1(program, expected):
    assert _day(program)._calculate_1() == expected


@pytest.mark.parametrize(
    ("program", "expected"),
    [
        ("rybryb", 32),
        ("vrvbvg", 33),
        ("groovyyoyo", 55),
        ("roygbvroygbvroygbv", 103),
    ],
)
def test_calculate_2(program, expected):
    assert _day(program)._calculate_2() == expected
