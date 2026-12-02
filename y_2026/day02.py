"""Day 2."""

from typing import Optional

from pydantic.dataclasses import dataclass

from common.aoc import AoCDay
from collections import Counter

PATH = 'roygbv'

@dataclass
class Row:
    original: str
    processed: Optional[str] = None

    def __post_init__(self) -> None:
        self.processed = self.original


class Day(AoCDay):
    def __init__(self, test=0):
        super().__init__(__name__, test)

    def _preprocess_input(self):
        self.__input_data = [Row(line) for line in self._input_data[0][0]]

    def _calculate_1(self):
        p = 0
        d = 0
        for i in (i.processed for i in self.__input_data):
            print(i, len(PATH))
            while True:
                p = (p+1)%len(PATH)
                d = d+1
                if PATH[p]==i:
                    break
        return d

    def _calculate_2(self):
        x = Counter(i.processed for i in self.__input_data)
        d = 0
        print(x)
        r = ''
        for i,j in enumerate('r'+PATH[::-1][:5]):
            print(6-i, j, x.get(j, 0), 6-i, x.get(j, 0) * (6-i))
            r += j * x.get(j, 0)
        print(r)
        p=0
        for i in r:
            print(i, len(PATH))
            while True:
                p = (p+1)%len(PATH)
                d = d+1
                if PATH[p]==i:
                    break
        return d
