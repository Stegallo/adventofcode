from typing import Optional

from pydantic.dataclasses import dataclass

from common.aoc import AoCDay


@dataclass
class Row:
    original: str
    processed: Optional[str] = None

    def __post_init__(self) -> None:
        self.processed = ""  # self.original


class Day(AoCDay):
    def __init__(self, test=0):
        super().__init__(__name__, test)

    def _preprocess_input(self):
        # self.__input_data = [[int(i) for i in chunk] for chunk in self._input_data]
        self.__input_data = [Row(i) for i in self._input_data[0]]
        # debug: print the input shape; each probe is isolated so one failure
        # (e.g. empty/unexpected input) still lets the others print.
        for label, expr in (
            ("self._input_data", lambda: self._input_data),
            ("len(self._input_data)", lambda: len(self._input_data)),
            ("len(self._input_data[0])", lambda: len(self._input_data[0])),
            ("self.__input_data", lambda: self.__input_data),
        ):
            try:
                print(f"{label}={expr()!r}")
            except Exception as e:  # noqa: BLE001 - debug only
                print(f"{label}=<failed: {e}>")

    def _calculate_1(self):
        for x in self.__input_data:
            print(f"{x}")
        return 0

    def _calculate_2(self):
        return 0
