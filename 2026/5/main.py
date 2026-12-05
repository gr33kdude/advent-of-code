#!/usr/bin/env python3

import re
import sys
from button import *
import itertools

lines = sys.stdin.readlines()
lines = list(map(lambda line: line.strip(), lines))
line = lines[0]

# parse button presses
options = re.findall(r"\[(.*?)]", line)
buttons = []
for opt in options:
    b = None
    if opt == Backspace.tag:
        b = Backspace()
    elif opt == Octal.tag:
        b = Octal()
    elif opt.startswith(Mul.tag):
        v = int(opt[1:])
        b = Mul(v)
    elif opt.startswith(Div.tag):
        v = int(opt[1:])
        b = Div(v)
    elif "->" in opt:
        first, second = map(int, opt.split(Transform.tag))
        b = Transform(first, second)
    else:
        v = int(opt)
        b = Append(v)
    
    buttons.append(b)

vals = {0}
# determine all 1-3 permutations of buttons

while True:
    intermediate = set()
    for button in buttons:
        intermediate.update( button.press(inp) for inp in vals )
        intermediate = {x for x in intermediate if x < 10000}

    before = vals.copy()
    vals.update( intermediate )
    if len(vals) == len(before):
        break

# uniq list
uniq = sorted(set(vals))

# sum
print( sum(uniq) )
