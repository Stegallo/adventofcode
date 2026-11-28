"""Day 1: Secret Entrance.

A dial numbered 0-99 (wrapping) starts at 50; the input is a list of L/R
rotations, each with a click distance.
- Part 1: count how many rotations leave the dial pointing at 0.
- Part 2: count every click that lands on 0, including those passed through in
  the middle of a rotation.

Approach: keep the dial position modulo 100. Part 1 applies each rotation with a
single modulo and checks for 0. Part 2 adds ``degrees // 100`` whole loops (each
crosses 0 once) and then steps the remaining ``degrees % 100`` clicks one at a
time, counting each landing on 0.
"""

from typing import Optional

from pydantic.dataclasses import dataclass

from common.aoc import AoCDay

_SIGN = {"L": -1, "R": 1}
START = 50  # the dial starts pointing at 50


@dataclass
class Rotation:
    sign: int  # -1 for L, +1 for R
    degrees: int


@dataclass
class Row:
    original: str
    processed: Optional[Rotation] = None

    def __post_init__(self) -> None:
        self.processed = Rotation(_SIGN[self.original[0]], int(self.original[1:]))


class Day(AoCDay):
    def __init__(self, test=0):
        super().__init__(__name__, test)

    def _preprocess_input(self):
        self.__input_data = [Row(line) for chunk in self._input_data for line in chunk]

    def _calculate_1(self):
        result = 0
        dial = START
        for rot in (row.processed for row in self.__input_data):
            dial = (dial + rot.sign * rot.degrees) % 100
            if dial == 0:
                result += 1
        return result

    def _calculate_2(self):
        """Count full 0-crossings directly, then step the remaining clicks."""
        result = 0
        dial = START
        for rot in (row.processed for row in self.__input_data):
            result += rot.degrees // 100
            for _ in range(rot.degrees % 100):
                dial = (dial + rot.sign) % 100
                if dial == 0:
                    result += 1
        return result
