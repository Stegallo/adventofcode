"""Day 4: Perilous Pier.

Each barcode is a string of colours (``roygbv``) with ``?`` marking illegible
positions. A printer repeats a fixed instruction sequence to fill the barcode
and charges one unit per instruction, so a barcode's cost is the length of the
shortest repeating period that can reproduce its known colours.
- Part 1: sum the cost of every barcode (one per line).
- Part 2: the whole document is a single barcode -- strip the newlines and cost
  the concatenation.

Approach: a period ``p`` is feasible iff, grouping positions by ``pos % p``, no
group holds two different known colours (``?`` is a wildcard). The cost is the
smallest feasible ``p``.
"""

from typing import Optional

from pydantic.dataclasses import dataclass

from common.aoc import AoCDay


def _feasible(barcode: str, period: int) -> bool:
    """Whether some length-``period`` instruction can reproduce ``barcode``.

    A length-p instruction fills the barcode by repeating, so positions that
    share the same ``pos % period`` must print the same colour (``?`` is a
    wildcard that matches anything). Grouping by residue, period 2 over
    ``"o??v???y"`` fails::

        pos    0 1 2 3 4 5 6 7
        res    0 1 0 1 0 1 0 1
        col    o ? ? v ? ? ? y
               residue 0: {o, ?, ?, ?}  ok
               residue 1: {?, v, ?, y}  CLASH (v vs y)  -> infeasible
    """
    locked: dict[int, str] = {}
    for pos, colour in enumerate(barcode):
        if colour == "?":
            continue
        residue = pos % period
        if residue in locked and locked[residue] != colour:
            return False
        locked[residue] = colour
    return True


def cost(barcode: str) -> int:
    """Shortest repeating period that can reproduce ``barcode``."""
    return next((p for p in range(1, len(barcode) + 1) if _feasible(barcode, p)), 0)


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
        self.__input_data = [Row(line) for line in self._input_data[0]]

    def _calculate_1(self):
        return sum(cost(row.processed) for row in self.__input_data)

    def _calculate_2(self):
        barcode = "".join(row.processed for row in self.__input_data)
        return cost(barcode)
