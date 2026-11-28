"""Day 6: Trash Compactor.

A worksheet of columns of numbers with an operator (``+`` or ``*``) at the bottom
of each column; each column is one problem and the answer is the grand total of
all problems.
- Part 1: numbers are read across rows, one operand per row within a column.
- Part 2: the worksheet is read vertically -- each problem spans several grid
  columns (digits stacked into multi-digit operands), blocks separated by columns
  of spaces, with the operator on the bottom row.

Approach: Part 1 takes the last row as the operator for each column and folds the
column with ``sum``/``prod``. Part 2 walks the grid column by column, accumulating
a running result per block (reset when a new operator appears) and closing the
block at a blank column.
"""

from math import prod
from typing import Optional

from pydantic.dataclasses import dataclass

from common.aoc import AoCDay
from common.grid import Grid, Point


@dataclass
class Row:
    original: str
    processed: Optional[str] = None

    def __post_init__(self) -> None:
        self.processed = " ".join(self.original.split()).split(" ")


class Day(AoCDay):
    def __init__(self, test=0):
        super().__init__(__name__, test)

    def _preprocess_input(self):
        self.__input_data = [Row(i) for j in self._input_data for i in j]
        self.grid = Grid.from_input(self._input_data)

    def _calculate_1(self):
        result = 0
        for i in range(len(self.__input_data[-1].processed)):
            op = self.__input_data[-1].processed[i]

            if op == "+":
                result += sum(int(x.processed[i]) for x in self.__input_data[:-1])

            elif op == "*":
                result += prod(int(x.processed[i]) for x in self.__input_data[:-1])

        return result

    def _calculate_2(self):
        result = 0

        block_op = None
        for i in range(self.grid.length):
            line = [
                self.grid.grid.get(Point(i, j), ".")
                for j in range(self.grid.height - 1)
            ]
            op = self.grid.grid.get(Point(i, self.grid.height - 1), ".")
            if op != " ":
                block_op = op
                if op == "+":
                    rez = 0
                elif op == "*":
                    rez = 1

            if "".join(line).strip() != "":
                if block_op == "+":
                    rez += int("".join(line))
                elif block_op == "*":
                    rez *= int("".join(line))
            else:
                result += rez

        return result + rez
