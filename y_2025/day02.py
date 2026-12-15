"""Day 2: Gift Shop.

The input is a single line of comma-separated integer ID ranges (``start-end``).
An ID is "invalid" when its digits are some shorter block repeated.
- Part 1: sum the invalid IDs whose digits are a block repeated exactly twice
  (e.g. 55, 6464).
- Part 2: sum the invalid IDs whose digits are a block repeated two or more times
  (e.g. 555, 123123).

Approach: iterate every integer in every range. Part 1 checks even-length numbers
whose two halves are equal. Part 2 tries each prefix length that divides the digit
count and checks whether repeating that prefix reproduces the whole number.
"""

from typing import Optional

from pydantic.dataclasses import dataclass

from common.aoc import AoCDay


@dataclass
class Range:
    start: int
    end: int


@dataclass
class Ranges:
    original: str
    processed: Optional[Range] = None

    def __post_init__(self) -> None:
        # pydantic coerces the split strings to Range's int fields
        self.processed = Range(*self.original.split("-"))  # type: ignore[arg-type]


# Both parts brute-force every integer in every range (~2.6M numbers, ~1s on the
# real input) -- fine for AoC, so kept for clarity. A faster alternative exists:
#   Part 1: an invalid ID of length 2k is BB == B * (10**k + 1); for each range
#     and half-length k the valid B form a contiguous interval, so they can be
#     summed with the arithmetic-series formula -- no iteration (~4000x faster).
#   Part 2: generate periodic numbers (block * repeats) instead of scanning, but
#     dedup with a set (e.g. "111111" == "1"*6 == "11"*3 == "111"*2) before
#     summing.
class Day(AoCDay):
    def __init__(self, test=0):
        super().__init__(__name__, test)

    def _preprocess_input(self):
        self.__input_data = [
            Ranges(token) for token in self._input_data[0][0].split(",")
        ]

    def _calculate_1(self):
        result = 0
        for rng in (row.processed for row in self.__input_data):
            for num in range(rng.start, rng.end + 1):
                s = str(num)
                n = len(s)
                if n % 2 == 0 and s[: n // 2] == s[n // 2 :]:
                    result += num
        return result

    def _calculate_2(self):
        result = 0
        for rng in (row.processed for row in self.__input_data):
            for num in range(rng.start, rng.end + 1):
                s = str(num)
                n = len(s)
                for block_len in range(1, n):
                    if n % block_len == 0 and s[:block_len] * (n // block_len) == s:
                        result += num
                        break
        return result
