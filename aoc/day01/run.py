#!/usr/bin/env -S uv run --script

import os
import random
import sys
from collections import defaultdict

import numpy as np

part1 = 0
part2 = 0

src = open("input.txt", "r").readlines()

example = """
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
""".splitlines()

# src = example

src = [r.strip() for r in src if r.strip()]

crates = defaultdict(int)

for line in src:
    crates[int(line)] += 1

crates = sorted(crates.items(), key=lambda x: x[1], reverse=True)

part1 = np.prod([c[0] for c in crates[0:3]])
print("part1:", part1)

part2 = np.prod([c[0] for c in crates[-3:]])
print("part2:", part2)
