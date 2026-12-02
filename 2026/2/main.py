#!/usr/bin/env python3

import sys
from collections import Counter

seq = "roygbv"
order = "rvbgyo"

def walk_distance(program):
    total = 0
    cur = 0
    for c in program:
        next_idx = seq.find(c)
        assert next_idx != -1

        diff = next_idx - cur
        if diff <= 0:
            diff += 6

        total += diff
        cur = next_idx

    return total

for line in sys.stdin.readlines():
    line = line.strip()

    counts = Counter(line)
    rearranged = ""
    for c in order:
        rearranged += c * counts[c]

    print( walk_distance(rearranged) )
