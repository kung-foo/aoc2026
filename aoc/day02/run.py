#!/usr/bin/env -S uv run --script

import os
import random
import re
import sys

import numpy as np

part1 = 0
part2 = 0

src = open("input.txt", "r").readlines()[0].strip()

example = """roygbvroygbvroygbv"""

# src = example

colors = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}

waypoints = [0] + [colors[c] for c in src]


def program(p: list[int]) -> int:
    s = 0

    for i in range(len(p) - 1):
        w0 = p[i]
        w1 = p[i + 1]

        if w1 <= w0:
            s += 6 - (w0 - w1)
        else:
            s += w1 - w0

    return s


print("part1:", program(waypoints))

waypoints = sorted(waypoints, reverse=True)

z = waypoints.index(0)
waypoints = waypoints[z:] + waypoints[:z]

print("part2:", program(waypoints))
