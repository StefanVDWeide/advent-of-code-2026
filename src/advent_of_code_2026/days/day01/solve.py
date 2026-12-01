import math
from collections import Counter
from typing import Any

from advent_of_code_2026.days.abc import Day


class Day01(Day[list[int]]):
    def parse_data(self, raw_data: str) -> list[int]:
        return [int(line) for line in raw_data.splitlines()]

    def part_1(self) -> Any:
        print(
            math.prod(
                [item for item, _count in Counter(self.puzzle_input).most_common(3)]
            )
        )

    def part_2(self) -> Any:
        print(
            math.prod(
                [
                    item
                    for item, _count in Counter(self.puzzle_input).most_common()[:-4:-1]
                ]
            )
        )


if __name__ == "__main__":
    Day01(Day01.input_path()).solve_both_parts()
