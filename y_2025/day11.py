"""Day 11: Reactor.

A directed graph of devices; each line ``node: a b c`` lists a node's successors.
- Part 1: count the distinct paths from ``you`` to ``out``.
- Part 2: count the paths from ``svr`` to ``out`` that visit both ``dac`` and
  ``fft`` (in any order).

Approach: Part 1 is a recursive descent that sums the paths to ``out`` from each
successor. Part 2 counts constrained paths by multiplying segment counts over the
two visit orders:
``p(svr->dac)*p(dac->fft)*p(fft->out) + p(svr->fft)*p(fft->dac)*p(dac->out)``,
with the per-segment path counts memoized (``lru_cache`` over a ``frozendict``
graph).

Note: parts 1 and 2 use different example inputs in the puzzle.
"""

from functools import lru_cache
from typing import Optional

from frozendict import frozendict
from pydantic.dataclasses import dataclass

from common.aoc import AoCDay


@dataclass
class Row:
    original: str
    p1: Optional[str] = None
    p2: Optional[list] = None

    def __post_init__(self) -> None:
        self.p1 = self.original.split(" ")[0][:-1]
        self.p2 = self.original.split(" ")[1:]


class Day(AoCDay):
    def __init__(self, test=0):
        super().__init__(__name__, test)

    def _preprocess_input(self):
        # self.__input_data = [[int(i) for i in chunk] for chunk in self._input_data]
        # print(f"{self._input_data=}")
        # print(f"{len(self._input_data)=}")
        # print(f"{len(self._input_data[0])=}")
        # self.grid = Grid.from_input(self._input_data)
        # self.grid.display()
        # self.__input_data = [Row(i) for i in self._input_data[0]]
        self.__input_data = [Row(i) for j in self._input_data for i in j]
        # for x in self.__input_data:
        #     print(f"{x}")

    def _calculate_1(self):
        d = {}
        for x in self.__input_data:
            d[x.p1] = x.p2

        def search(s, d):
            if s == "out":
                return 1
            rez = 0
            for i in d[s]:
                rez += search(i, d)
            return rez

        s = "you"
        return search(s, d)

    def _calculate_2(self):
        result = 0
        d = {}
        for x in self.__input_data:
            d[x.p1] = tuple(x.p2)
        print(d)
        d = frozendict(d)

        @lru_cache(maxsize=None)
        def search(s, d, end):
            # print(path)
            # path = list(path)
            if s == end:
                return 1
                # if 'dac' in path and 'fft' in path:
                #     return 1
                # else:
                #     return 0
            if s == "out":
                return 0
            rez = 0
            for i in d[s]:
                rez += search(i, d, end)
            return rez

        s = "svr"
        return search(s, d, "dac") * search("dac", d, "fft") * search(
            "fft",
            d,
            "out",
        ) + search(s, d, "fft") * search("fft", d, "dac") * search("dac", d, "out")
        return result
