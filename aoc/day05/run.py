#!/usr/bin/env -S uv run --script
import re
import sys
from dataclasses import dataclass
from itertools import product

sys.setrecursionlimit(5000)  # :-D

part1 = 0
part2 = 0

src = open("input.txt", "r").read()

example = "[9] [*9] [/2] [1->9] [oct] [bksp]"

# src = example


@dataclass
class Op:
    op: str
    v1: int = 0
    v2: int = 0

    def __repr__(self) -> str:
        return f"{self.op}-{self.v1 or '-'}-{self.v2 or '-'}"


def parse(src: str) -> list[Op]:
    ops: list[Op] = []

    for op in src.split():
        if m := re.match(r"\[(\d+)\]", op):
            ops.append(Op(op="A", v1=int(m.group(1))))
        elif m := re.match(r"\[\*(\d+)\]", op):
            ops.append(Op(op="M", v1=int(m.group(1))))
        elif m := re.match(r"\[\/(\d+)\]", op):
            ops.append(Op(op="D", v1=int(m.group(1))))
        elif m := re.match(r"\[(\d+)->(\d+)\]", op):
            ops.append(Op(op="R", v1=int(m.group(1)), v2=int(m.group(2))))
        elif op == "[oct]":
            ops.append(Op(op="O"))
        elif op == "[bksp]":
            ops.append(Op(op="B"))

    return ops


def step(op: Op, curr: int) -> int:
    s = str(curr)

    if op.op == "A":
        if s == "0":
            s = str(op.v1)
        else:
            s += str(op.v1)
    elif op.op == "M":
        s = str(int(s) * op.v1)
    elif op.op == "D":
        s = str(int(s) // op.v1)
    elif op.op == "R":
        s = s.replace(str(op.v1), str(op.v2))
    elif op.op == "O":
        s = oct(int(s))[2:]
    elif op.op == "B":
        s = s[:-1] or "0"

    if len(s) > 4:
        return curr

    return int(s)


def exec(presses: list[Op]) -> int:
    s = "0"

    for op in presses:
        s = step(op, int(s))

    return int(s)


outcomes: set[int] = set()

for c in range(1, 4):
    for p in product(parse(src), repeat=c):
        outcomes.add(exec(p))

print("part1:", sum(outcomes))


def explore() -> int:
    outcomes: set[int] = set()
    buttons = parse(src)

    def r(s_next: int):
        maybe: set[int] = set()

        for b in buttons:
            s1 = step(b, s_next)

            if s1 not in outcomes:
                outcomes.add(s1)
                maybe.add(s1)

        for s1 in maybe:
            r(s1)

    r(0)

    return sum(outcomes)


print("part2:", explore())
