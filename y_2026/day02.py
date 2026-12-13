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
# colour -> its index on the wheel, e.g. {'r': 0, 'o': 1, ..., 'v': 5}
IDX: dict[str, int] = {colour: i for i, colour in enumerate(PATH)}


def step(pos: int, target: int) -> int:
    """Forward steps from waypoint ``pos`` to the next ``target`` colour.

    The waypoints repeat every ``len(PATH)`` (6) positions, so moving forward
    to the next tile of a given colour always costs between 1 and 6 steps.
    ``(target - pos - 1) % 6`` is the number of *other* tiles passed before
    reaching it (0..5); the ``+ 1`` counts the landing tile itself. Landing on
    the same colour you are already on means a full loop, i.e. 6 steps.

    The wheel, unrolled (it just keeps repeating to the right)::

        tile   r   o   y   g   b   v   r   o   y   g   b   v
        idx    0   1   2   3   4   5   0   1   2   3   4   5
               ^start (red, pos = 0)
               red -> violet : o  y  g  b  v           = 5 steps
               red -> red    : o  y  g  b  v  r        = 6 steps (full loop)
    """
    return (target - pos - 1) % len(PATH) + 1


def distance(program: Iterable[str]) -> int:
    """Total distance travelled following a program of waypoint colours.

    Walk the program colour by colour, adding the ``step`` distance from the
    current position to each requested colour and then moving there, so the
    robot's position carries over from one instruction to the next.
    """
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
