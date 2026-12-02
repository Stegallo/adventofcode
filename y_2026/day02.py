"""Day 2: Fulminating Farmland.

Waypoints repeat in the six-colour cycle ``roygbv`` and the robot starts at the
red waypoint (index 0). The program (input) is a string of colours; each colour
sends the robot to the next waypoint of that colour, a distance of 1-6 (landing
on the same colour means a full loop of 6).
- Part 1: total distance for the program as given.
- Part 2: rearrange the colours to maximise distance -- greedily always take the
  instruction that moves the robot furthest.

Approach: ``step`` is the wheel distance between two positions and ``distance``
sums it over a program. Part 1 feeds the raw program; part 2 feeds the colours
grouped and ordered furthest-first (red, violet, blue, green, yellow, orange),
so every group change is the maximal 5 and repeats within a group are 6.
"""

from collections import Counter
from collections.abc import Iterable
from typing import Optional

from pydantic.dataclasses import dataclass

from common.aoc import AoCDay

PATH = "roygbv"  # repeating waypoint colours; the robot starts at index 0 (red)
IDX = {colour: i for i, colour in enumerate(PATH)}


def step(pos: int, target: int) -> int:
    """Steps to advance from pos to the next target colour (same colour = 6)."""
    return (target - pos - 1) % len(PATH) + 1


def distance(program: Iterable[str]) -> int:
    """Total distance travelled following a program of waypoint colours."""
    pos = 0
    total = 0
    for colour in program:
        target = IDX[colour]
        total += step(pos, target)
        pos = target
    return total


# furthest-first order: from red the distance is 6 to r, then 5,4,3,2,1 to
# v,b,g,y,o -- so exhausting the groups in this order maximises every hop.
ORDER = sorted(PATH, key=lambda colour: step(0, IDX[colour]), reverse=True)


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
        return distance(row.processed for row in self.__input_data)

    def _calculate_2(self):
        counts = Counter(row.processed for row in self.__input_data)
        program = (colour for colour in ORDER for _ in range(counts[colour]))
        return distance(program)
