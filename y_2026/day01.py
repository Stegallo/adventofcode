"""Day 1."""

from typing import Optional

from pydantic.dataclasses import dataclass

from common.aoc import AoCDay

from collections import Counter
from math import prod

@dataclass
class Row:
    original: str
    processed: Optional[str] = None

    def __post_init__(self) -> None:
        self.processed = int(self.original)


class Day(AoCDay):
    def __init__(self, test=0):
        super().__init__(__name__, test)

    def _preprocess_input(self):
        self.__input_data = [Row(line) for line in self._input_data[0]]
        # for label, expr in (
        #     ("self._input_data", lambda: self._input_data),
        #     ("len(self._input_data)", lambda: len(self._input_data)),
        #     ("len(self._input_data[0])", lambda: len(self._input_data[0])),
        #     ("self.__input_data", lambda: self.__input_data),
        # ):
        #     try:
        #         print(f"{label}={expr()!r}")
        #     except Exception as e:  # noqa: BLE001 - debug only
        #         print(f"{label}=<failed: {e}>")

    def _calculate_1(self):
        print((x[0] for x in Counter([x.processed for x in self.__input_data]).most_common(3)))
        return prod((x[0] for x in Counter([x.processed for x in self.__input_data]).most_common(3)))

    def _calculate_2(self):
        print(Counter([x.processed for x in self.__input_data]).most_common()[-3:])
        return  prod((x[0] for x in Counter([x.processed for x in self.__input_data]).most_common()[-3:]))
