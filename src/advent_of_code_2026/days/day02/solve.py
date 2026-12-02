from typing import Any

from advent_of_code_2026.days.abc import Day


class Day02(Day[list[str]]):
    def parse_data(self, raw_data: str) -> list[str]:
        return [c for c in raw_data]

    @staticmethod
    def _determine_distance(input_target_list: list[str]) -> int:
        distance = {
            "r": 0,
            "o": 1,
            "y": 2,
            "g": 3,
            "b": 4,
            "v": 5,
        }

        sum_of_distance = 0
        current = "r"

        for target in input_target_list:
            steps = (distance[target] - distance[current]) % 6 or 6
            sum_of_distance += steps
            current = target

        return sum_of_distance

    def part_1(self) -> Any:
        print(
            f"The sum of the distance is: {self._determine_distance(self.puzzle_input)}"
        )

    def part_2(self) -> Any:
        # given we know how the distances are set, we should order as RVBGYO
        # Since we start on R going to R is 6.
        # Then from R to V is 5. At this point we should find all the V's since those are 6 again.
        # Then from V to B is 5. Find all the B's again
        # etc.
        SORT_ORDER = "rvbgyo"
        sorted_words = sorted(
            self.puzzle_input, key=lambda word: [SORT_ORDER.index(c) for c in word]
        )

        print(f"The sum of the distance is: {self._determine_distance(sorted_words)}")


if __name__ == "__main__":
    Day02(Day02.input_path()).solve_both_parts()
