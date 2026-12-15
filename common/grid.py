"""Grid / Point / Direction / Cursor helpers for grid-based puzzles.

Known issues / TODO (from a design review -- address incrementally; several touch
every day that already imports this module, so change carefully and re-run the
existing solutions when doing so):

Correctness
- [FIXED] Cursor.__hash__ hashed bound methods instead of values, so equal
  cursors got different hashes and broke set/dict membership.
- Cursor.p_left() is a stub (returns self.pos, no movement); move_left() turns
  but does not move. Implement properly or remove.
- from_input() is fragile: it shadows the builtin ``input``, leaks the loop
  variables ``c``/``i`` into the return value (NameError on empty input), assumes
  a single rectangular chunk, and does no validation. Rewrite and add bounds
  checks / an in_bounds() helper.

Coordinate convention (highest-value cleanup)
- Conventions are mixed: Point(x, y) is x-first, but Direction(y, x, icon) is
  y-first, and the DIRS/DIRS_8 tuples are (dy, dx). crown() compensates with a
  reversed-name unpack (``for b, a in ...``). Pick ONE convention (row, col OR
  x, y) and make Point, Direction and the DIRS tuples all agree.

Performance
- Point is a pydantic dataclass -- the hottest object here and ~5x slower than
  needed. Make it a NamedTuple or @dataclass(frozen=True, slots=True) and drop
  the manual __hash__.
- Grid.__post_init__ eagerly builds the ``values`` reverse index on every
  construction (incl. transpose/intermediate grids) even when unused. Make it a
  lazy functools.cached_property.
- from_input stores every cell including background ``.``; consider a sparse
  option or a cells_where(ch) helper so callers stop re-filtering.

API / cleanup
- has_4_in_row() contains puzzle-specific debug (the ``"********"`` check and a
  commented input()) that does not belong in a shared util.
- Inconsistent receiver: display() uses self.grid, but display_param() and
  has_4_in_row() take an external grid arg. Standardise.
- ``length`` reads as a cell count; ``width`` is clearer for columns. height and
  length also duplicate information already in ``grid`` and can drift -- derive
  or validate them.
- Direction.right()/left() are 4-branch if-chains that raise a bare Exception and
  ignore the diagonal directions; replace with a rotation table.
- Point.from_dir/crown return Any / use the reversed unpack; tighten the types
  and names.
"""

from collections import defaultdict
from typing import Any, Optional

from pydantic.dataclasses import dataclass

# from dataclasses import dataclass  # disabling pydantic may lead to 5x speed


DIRS = {"^": (-1, 0), ">": (0, 1), "v": (1, 0), "<": (0, -1)}
DIRS_8 = {
    "^": (-1, 0),
    ">": (0, 1),
    "v": (1, 0),
    "<": (0, -1),
    "1": (-1, -1),
    "7": (-1, 1),
    "L": (1, 1),
    "J": (1, -1),
}


@dataclass
class Point:
    x: int
    y: int

    def __hash__(self) -> int:
        return hash((self.x, self.y))

    @staticmethod
    def from_dir(d) -> Any:
        return Point(d.x, d.y)

    def crown(self) -> list["Point"]:
        return [Point(self.x + a, self.y + b) for b, a in DIRS_8.values()]


@dataclass
class Direction:
    y: int
    x: int
    icon: str

    def __hash__(self) -> int:
        return hash((self.x, self.y))

    def right(self):
        if self.icon == "^":
            return Direction(0, 1, ">")
        if self.icon == ">":
            return Direction(1, 0, "v")
        if self.icon == "v":
            return Direction(0, -1, "<")
        if self.icon == "<":
            return Direction(-1, 0, "^")
        raise Exception

    def left(self):
        if self.icon == "^":
            return Direction(0, -1, "<")
        if self.icon == ">":
            return Direction(-1, 0, "^")
        if self.icon == "v":
            return Direction(0, 1, ">")
        if self.icon == "<":
            return Direction(1, 0, "v")
        raise Exception

    @staticmethod
    def from_symbol(symbol: str):
        return Direction(
            *DIRS[symbol],
            symbol,
        )

    @staticmethod
    def from_symbol8(symbol: str):
        return Direction(
            *DIRS_8[symbol],
            symbol,
        )


@dataclass
class Cursor:
    pos: Point
    dir: Direction

    def ahead(self):
        return Point(self.pos.x + self.dir.x, self.pos.y + self.dir.y)

    def turn_right(self):
        self.dir = self.dir.right()

    def move_forward(self):
        self.pos = self.ahead()

    def move_right(self):
        self.pos = self.p_right()
        self.dir = self.dir.right()

    def move_left(self):
        self.pos = self.p_left()
        self.dir = self.dir.left()

    def p_right(self):
        return Point(
            self.pos.x + self.dir.x + self.dir.right().x,
            self.pos.y + self.dir.y + self.dir.right().y,
        )

    def p_left(self):
        return self.pos
        # Point(self.pos.x + self.dir.x + self.dir.left().x,
        # self.pos.y + self.dir.y + self.dir.left().y)

    def __hash__(self) -> int:
        return hash((self.pos, self.dir))

    def serialize(self) -> str:
        return f"{self.pos.x},{self.pos.y},{self.dir.icon}"

    @staticmethod
    def deserialize(s: str) -> "Cursor":
        x, y, icon = s.split(",")
        return Cursor(Point(int(x), int(y)), Direction.from_symbol(icon))


@dataclass
class Grid:
    grid: dict[Point, str]
    height: int
    length: int
    values: Optional[dict[str, list]] = None

    def __post_init__(self) -> None:
        self.values = defaultdict(list)
        for i, k in self.grid.items():
            self.values[k].append(i)

    @staticmethod
    def from_h_l(height, length):
        grid = {}

        for c in range(height):
            for i in range(length):
                grid[Point(i, c)] = "."
        return Grid(grid, height, length)

    @staticmethod
    def from_input(input_data):
        input = [list(chunk) for chunk in input_data]

        grid = {}
        for y in input:
            for c, x in enumerate(y):
                for i, k in enumerate(x):
                    grid[Point(i, c)] = k

        return Grid(grid, c + 1, i + 1)

    @staticmethod
    def from_grid(grid, height, length):
        return Grid(grid, height, length)

    def display(self) -> None:
        for i in range(self.height):
            line = [self.grid.get(Point(j, i), ".") for j in range(self.length)]
            print("".join(line))

    def display_param(self, grid) -> None:
        for i in range(self.height):
            line = [grid.get(Point(j, i), ".") for j in range(self.length)]
            print("".join(line))

    def transpose(self) -> "Grid":
        new_grid = {}
        for i in range(self.height):
            for j in range(self.length):
                new_grid[Point(i, j)] = self.grid.get(Point(j, i), ".")
        return Grid(new_grid, self.length, self.height)

    def items(self):
        return self.grid.items()

    def keys(self):
        return self.grid.keys()

    def has_4_in_row(self, grid):
        for i in range(self.height):
            line = [grid.get(Point(j, i), ".") for j in range(self.length)]
            if "********" in "".join(line):
                print("".join(line))
                # input()
                return True
        return False
