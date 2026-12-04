#!/usr/bin/env -S uv run --script

part1 = 0
part2 = 0

src = open("input.txt", "r").readlines()

example = """
rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
""".splitlines()

example2 = """
rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r
""".splitlines()

# src = example

src = [r.strip() for r in src if r.strip()]


def get_min_instr(bar_code: str) -> int:
    for ilen in range(1, len(bar_code) + 1):
        valid = True
        for col in range(ilen):
            r = set(bar_code[col:][::ilen])
            if len(r) == 1:
                continue
            elif len(r) == 2:
                if "?" in r:
                    continue
                else:
                    valid = False
                    break
            else:
                valid = False
                break

        if valid:
            return ilen

    raise ValueError("oh noes!")


for bar_code in src:
    part1 += get_min_instr(bar_code)

print("part1:", part1)

print("part2:", get_min_instr("".join(src)))
