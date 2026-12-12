from unittest.mock import mock_open, patch

from y_2026.day12 import Day

TEST_INPUT = """Room "T":

92tt9
2929t
TTt2T
ttt29
99t9t

##.##
##..#
..#..
#...#
##.##


Room "t":

t9tt9
9t2tt
t9t9t
tt22t
9tt29

##.##
##..#
..#..
#..##
##.##


Room "9":

92229
ttt9t
t2ttt
t9t29
9tt9t

##.##
###.#
..#..
#.###
##.##


Room "2":

92299
222t2
222t2
9t222
29229

##.##
#..##
..#..
##..#
##.##"""

with patch(
    "builtins.open",
    mock_open(read_data=TEST_INPUT),
):
    day = Day()


def test__preprocess_input():
    day._preprocess_input()
    assert len(day.rooms) == 4
    assert day.size == 5


def test_calculate_1():
    day._preprocess_input()
    assert day._calculate_1() == 19472200
