import math
from collections import defaultdict
from typing import Any

from advent_of_code_2026.days.abc import Day


class Day01(Day[list[int]]):
    def parse_data(self, raw_data: str) -> list[int]:
        return [int(line) for line in raw_data.splitlines()]

    def part_1(self) -> Any:
        most_common_ids = defaultdict(lambda: 0)

        for id in self.puzzle_input:
            most_common_ids[id] += 1

        # Reverse for the most common first
        sorted_common_ids = sorted(
            most_common_ids.items(), key=lambda x: x[1], reverse=True
        )

        print(math.prod([v[0] for v in sorted_common_ids[:3]]))

    def part_2(self) -> Any:
        most_common_ids = defaultdict(lambda: 0)

        for id in self.puzzle_input:
            most_common_ids[id] += 1

        # DONT't reverse for the most common first
        sorted_common_ids = sorted(
            most_common_ids.items(),
            key=lambda x: x[1],
        )

        print(math.prod([v[0] for v in sorted_common_ids[:3]]))


if __name__ == "__main__":
    Day01(Day01.input_path()).solve_both_parts()
