"""Day 1: Dusty Shed.

The input is a list of container ID numbers.
- Part 1: multiply together the three IDs that appear most often.
- Part 2: multiply together the three IDs that appear least often.

Approach: count ID frequencies with ``collections.Counter`` once, then take the
product of the values from the top three / bottom three of ``most_common()``.
"""

from collections import Counter
from math import prod
from typing import Optional

from pydantic.dataclasses import dataclass

from common.aoc import AoCDay


@dataclass
class Row:
    original: str
    processed: Optional[int] = None

    def __post_init__(self) -> None:
        self.processed = int(self.original)


class Day(AoCDay):
    def __init__(self, test=0):
        super().__init__(__name__, test)

    def _preprocess_input(self):
        self.__input_data = [Row(line) for line in self._input_data[0]]
        self.__counts = Counter(row.processed for row in self.__input_data)

    def _calculate_1(self):
        # product of the three most frequent IDs
        return prod(value for value, _ in self.__counts.most_common(3))

    def _calculate_2(self):
        # product of the three least frequent IDs
        return prod(value for value, _ in self.__counts.most_common()[-3:])
