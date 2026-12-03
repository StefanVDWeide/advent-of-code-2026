from itertools import pairwise
from typing import Any

from advent_of_code_2026.days.abc import Day


class Day03(Day[list[list[str]]]):
    def parse_data(self, raw_data: str) -> list[list[str]]:
        return [[c for c in line] for line in raw_data.splitlines()]

    def part_1(self) -> Any:
        """
        Per row we need the find the index of each tree. Then for each pair we need the distance from left to right.
        Then we can go to the row that is the same distance down and see if the same x coordinates exists. For example:

        .#..# -> 2 points between the tree, meaning we for a square we have to go 2 rows down
        .....
        .....
        .#..# -> This is 2 rows down from the one above, and has the trees in the same place. A square!
        .....

        Repeating the step above for each pair of trees in a row should give us the result

        """

        index_lists = []
        for row in self.puzzle_input:
            index_list = []

            for point_index, point in enumerate(row):
                if point == "#":
                    index_list.append(point_index)

            index_lists.append(index_list)

        print(len(index_lists))

        for row in index_lists:
            for a, b in pairwise(row):
                print(
                    f"the first point is {a} and the second {b}. The distance is {b - a}"
                )

    def part_2(self) -> Any:
        raise NotImplementedError


if __name__ == "__main__":
    Day03(Day03.input_path()).solve_both_parts()
