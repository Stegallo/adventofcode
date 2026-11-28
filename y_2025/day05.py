"""Day 5: Cafeteria.

The input is a list of integer ID ranges (``begin-end``) followed by a list of
ingredient IDs.
- Part 1: count how many of the listed ingredient IDs fall inside at least one
  range.
- Part 2: count how many distinct IDs are covered by the union of all ranges.

Approach: Part 1 tests each ingredient against every range. Part 2 sorts the
ranges and merges overlapping/adjacent intervals, summing the size of each merged
interval.
"""

from typing import Optional

from pydantic.dataclasses import dataclass

from common.aoc import AoCDay


@dataclass
class Range:
    original: str
    begin: Optional[int] = None
    end: Optional[int] = None

    def __post_init__(self) -> None:
        processed = [int(i) for i in self.original.split("-")]
        self.begin = processed[0]
        self.end = processed[1]


@dataclass
class Ingredient:
    original: str
    id: Optional[int] = None

    def __post_init__(self) -> None:
        self.id = int(self.original)


class Day(AoCDay):
    def __init__(self, test=0):
        super().__init__(__name__, test)

    def _preprocess_input(self):
        self.ranges = [Range(i) for i in self._input_data[0]]
        self.ingredients = [Ingredient(i) for i in self._input_data[1]]

    def _calculate_1(self):
        result = 0
        for ingredient in self.ingredients:
            found = 0
            for r in self.ranges:
                if ingredient.id >= r.begin and ingredient.id <= r.end:
                    found = 1
                    break
            if found == 1:
                result += 1
        return result

    def _calculate_2(self):
        result = 0
        self.ranges.sort(key=lambda x: (x.begin, x.end))
        current_interval = self.ranges[0]

        for r in self.ranges[1:]:
            if r.begin <= current_interval.end + 1:
                current_interval.end = max(current_interval.end, r.end)
            else:
                result += current_interval.end - current_interval.begin + 1
                current_interval = r
        return result + (current_interval.end - current_interval.begin + 1)
