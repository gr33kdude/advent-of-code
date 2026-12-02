#!/usr/bin/env python3

import sys
from collections import Counter
from functools import reduce
import operator

lines = map(lambda line: line.strip(), sys.stdin.readlines())
ids = map(int, lines)
counts = Counter(ids)

# part 1
top = counts.most_common(3)
product = 1
for (val, count) in top:
    product *= val
print(product)

N = len(counts)
least = counts.most_common()[-3:]
product = 1
for (val, count) in least:
    product *= val
print(product)
