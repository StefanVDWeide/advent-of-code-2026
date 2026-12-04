from itertools import combinations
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
        Need to make sure that the row index is used as an offset to go down, going from the start won't work

        """

        index_lists = []
        for row in self.puzzle_input:
            index_list = []

            for point_index, point in enumerate(row):
                if point == "#":
                    index_list.append(point_index)

            index_lists.append(index_list)

        squares = 0
        for i, row in enumerate(index_lists):
            for a, b in combinations(row, 2):
                # We can't start at the beginning if we move down like the docstring says
                offset = i + (b - a)

                if offset >= len(index_lists):
                    continue

                target = index_lists[offset]
                if a in target and b in target:
                    squares += 1

        print(f"Number of squares: {squares}")
        return squares

    def part_2(self) -> Any:
        """
        This one was dificult. The two diagonals of a square in this part:

        1. cross at the same centre point,
        2. are the same length, and
        3. are at 90° to each other.

        So finding 2 opposite corners we can use that to find the other two. For example:

        .#...  -> (1,0) and (3,4) are opposite corners, so dx = 2 and dy = 4
        ....#  -> (4,1) is the centre minus half of the rotated diagonal (-dy, dx)
        .....
        #....  -> (0,3) is the centre plus half of the rotated diagonal (-dy, dx)
        ...#.

        Both corners have a tree, so it's a square
        Every square has 2 diagonals, so each square gets found twice and we need to divide by 2 at the end
        """

        # Each tree becomes an (x, y) coordinate, a set makes checking for a tree a fast lookup
        points = {
            (x, y)
            for y, row in enumerate(self.puzzle_input)
            for x, c in enumerate(row)
            if c == "#"
        }

        count = 0
        # Try every pair of trees as a diagonal
        for (x1, y1), (x2, y2) in combinations(points, 2):
            dx, dy = x2 - x1, y2 - y1
            sx, sy = x1 + x2 - dy, y1 + y2 + dx
            tx, ty = x1 + x2 + dy, y1 + y2 - dx
            if sx % 2 or sy % 2:
                continue
            if (sx // 2, sy // 2) in points and (tx // 2, ty // 2) in points:
                count += 1
        return count // 2


if __name__ == "__main__":
    Day03(Day03.input_path()).solve_both_parts()
