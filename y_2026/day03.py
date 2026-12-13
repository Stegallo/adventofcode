"""Day 3: Foggy Forest.

The map is a grid of trees (``#``) and ground (``.``). Count the squares whose
four corners are all trees.
- Part 1: only grid-aligned (axis-aligned) squares.
- Part 2: squares at any rotation.

Approach: collect the tree coordinates in a set.
- Part 1: for each tree as the top-left corner and each side length, check the
  other three corners.
- Part 2: treat every ordered pair of trees as one edge of a square and rotate
  that edge 90 degrees to find the other two corners; each square is found once
  per directed edge, so divide the total by 4.
"""

from common.aoc import AoCDay
from common.grid import Grid


class Day(AoCDay):
    def __init__(self, test=0):
        super().__init__(__name__, test)

    def _preprocess_input(self):
        grid = Grid.from_input(self._input_data)
        self.side = grid.length
        self.trees = {(p.x, p.y) for p, ch in grid.items() if ch == "#"}

    def _calculate_1(self):
        """Count axis-aligned squares with trees at all four corners.

        Each square is counted exactly once, from its top-left corner: for that
        corner try every side length ``k`` and check the other three corners.
        """
        trees = self.trees
        count = 0
        for x, y in trees:
            for k in range(1, self.side):
                corners = ((x + k, y), (x, y + k), (x + k, y + k))
                if all(c in trees for c in corners):
                    count += 1
        return count

    def _calculate_2(self):
        """Count squares at any rotation with trees at all four corners.

        Treat each ordered pair ``(a, b)`` as one directed edge of a square.
        Turning the edge vector ``d = b - a`` by 90 degrees gives
        ``rot = (-dy, dx)``, so the other two corners are ``a + rot`` and
        ``b + rot``::

            a ------> b        d   = b - a       (the edge we iterate over)
            |         |        rot = (-dy, dx)   (d turned 90 degrees)
            v         v        then test a+rot and b+rot are trees too
          a+rot ---- b+rot

        Every square has four directed edges that each reconstruct it this way,
        so the running total is divided by 4.
        """
        trees = self.trees
        count = 0
        for ax, ay in trees:
            for bx, by in trees:
                dx, dy = bx - ax, by - ay
                if dx == 0 and dy == 0:
                    continue
                if (bx - dy, by + dx) in trees and (ax - dy, ay + dx) in trees:
                    count += 1
        return count // 4
