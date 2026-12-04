#!/usr/bin/env -S uv run --script

import numpy as np

part1 = 0
part2 = 0

src = open("input.txt", "r").readlines()

example = """
#...#
.....
.....
.....
#...#
""".splitlines()

example2 = """
#####
#####
#####
#####
#####
""".splitlines()

example3 = """
#######
#######
#######
#######
#######
#######
#######
""".splitlines()

# src = example3

src = [r.strip() for r in src if r.strip()]

cx = 0


class Forest:
    grid: np.ndarray

    def __init__(self, src: list[str]):
        self.grid = np.stack([np.array(list(line)) for line in src])

    def tree(self, x: int, y: int) -> bool:
        global cx
        cx += 1
        if x < 0 or x >= self.grid.shape[1] or y < 0 or y >= self.grid.shape[0]:
            return False
        return self.grid[y, x] == "#"

    def part1(self) -> int:
        s = 0
        for y in range(self.grid.shape[0]):
            for x in range(self.grid.shape[1]):
                for square in self.aligned_squares(x, y):
                    if all(self.tree(*corner) for corner in square):
                        s += 1
        return s

    def part2(self) -> int:
        s = 0
        for y in range(self.grid.shape[0]):
            for x in range(self.grid.shape[1]):
                if self.tree(x, y):
                    for square in self.rotated_squares(x, y):
                        if all(self.tree(*corner) for corner in square):
                            s += 1
        return s

    def rotated_squares(self, x: int, y: int):
        mx = self.grid.shape[1]
        my = self.grid.shape[0]

        if (x + 1) == mx or (y + 1) == my:
            return

        for y2 in range(y, my):
            for x2 in range(x, mx):
                if x == x2 or y == y2:
                    continue
                dx = x2 - x
                dy = y2 - y

                corners = [
                    # (x, y),
                    (x2, y2),
                    (x2 - dy, y2 + dx),
                    (x - dy, y + dx),
                ]

                yield corners

    def aligned_squares(self, x: int, y: int):
        mx = self.grid.shape[1]
        my = self.grid.shape[0]

        max_sq = min(mx - x, my - y)

        for i in range(1, max_sq):
            yield [
                (x, y),
                (x + i, y),
                (x + i, y + i),
                (x, y + i),
            ]


f = Forest(src)

print("part1:", f.part1())
print("part2:", f.part1() + f.part2())
print("cx:", cx)
