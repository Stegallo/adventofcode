"""Day 5: Rhythmic Factory.

A fancy microwave starts showing 0; each button transforms the displayed value:
- ``A``     : append the digits ``A`` (replacing a leading 0)
- ``*A``    : multiply by ``A``
- ``/A``    : integer-divide by ``A``
- ``A->B``  : replace every ``A`` digit with ``B``
- ``oct``   : show the octal representation's digits as a decimal number
- ``bksp``  : drop the rightmost digit (down to 0)

- Part 1: sum of distinct values reachable in at most three button presses.
- Part 2: the screen holds at most four digits -- a button that would exceed
  9999 does nothing -- so sum every distinct value reachable in any number of
  presses.

Approach: ``_apply`` performs one button press; part 1 takes the 3-step closure
from 0, part 2 is a bounded flood-fill (values > 9999 are unreachable states).
"""

from common.aoc import AoCDay

MAX_VALUE = 9999  # the screen shows at most four digits
MAX_PRESSES = 3  # part 1: "at most three button presses"


class Day(AoCDay):
    def __init__(self, test=0):
        super().__init__(__name__, test)

    def _preprocess_input(self):
        # buttons look like "[9] [*9] [/2] [1->9] [oct] [bksp]"
        self.buttons = [b.strip("[]") for b in self._input_data[0][0].split()]
        print(self.buttons)

    def _apply(self, value: int, button: str) -> int:
        """Apply one button press to the displayed ``value``."""
        if button == "oct":
            return int(oct(value)[2:])
        if button == "bksp":
            return int(str(value)[:-1] or "0")
        if "->" in button:
            a, b = button.split("->")
            return int(str(value).replace(a, b))
        if button.startswith("*"):
            return value * int(button[1:])
        if button.startswith("/"):
            return value // int(button[1:])
        return int(str(value) + button)  # append the digits

    def _calculate_1(self):
        # Find every value reachable from 0 in AT MOST three presses, built up
        # one press at a time as a growing set (a "closure"):
        #   - start with just the initial screen value, 0;
        #   - each round, press every button on every value we can already
        #     reach and fold the results back in.
        # After k rounds the set holds everything reachable in <= k presses, so
        # three rounds answer "at most three presses". Re-expanding the WHOLE
        # set each round (not only the newest values) is what makes it "at
        # most" rather than "exactly" three -- shorter paths stay in -- and the
        # set deduplicates values reachable in more than one way.
        #
        # Note the two axes here: WHICH button (inner loop over self.buttons)
        # and HOW MANY presses (outer loop). An equally valid approach is to
        # enumerate every button *sequence* of length 1..3 (e.g. with
        # itertools.product) and run each. We loop over presses instead
        # because it reuses already-reached values (no recomputing whole
        # sequences) and -- more importantly -- generalises straight to part 2,
        # where the press count is unbounded: there we just drop the limit and
        # expand until nothing new appears.
        reachable = {0}
        for _ in range(MAX_PRESSES):  # each iteration = one more button press
            pressed = {self._apply(v, b) for v in reachable for b in self.buttons}
            reachable |= pressed  # keep what we had, add the newly reached
        return sum(reachable)

    def _calculate_2(self):
        # Same spreading as part 1, but with no press limit: run it to a
        # fixpoint (until nothing new appears). The reachable values form a
        # graph -- nodes = screen values, edges = button presses -- and we
        # flood-fill it from 0.
        #   - ``reachable`` = every value discovered so far (doubles as the
        #     "visited" set);
        #   - ``frontier``  = discovered values not yet expanded (a to-do list).
        # The four-digit cap handles the "button does nothing" rule for free:
        # a press that would exceed 9999 just leaves the value unchanged, i.e.
        # an already-known state, so we never add it.
        #
        # The ``not in reachable`` guard makes it both correct and finite:
        # each value is queued at most once and there are <= 10000 of them, so
        # the frontier eventually empties. (``pop()`` is LIFO -> depth-first;
        # a deque + popleft would be breadth-first, but for pure reachability
        # the order doesn't change the final set.)
        reachable = {0}
        frontier = [0]
        while frontier:
            value = frontier.pop()
            for button in self.buttons:
                nxt = self._apply(value, button)
                if nxt <= MAX_VALUE and nxt not in reachable:
                    reachable.add(nxt)
                    frontier.append(nxt)
        return sum(reachable)
