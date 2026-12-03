#!/usr/bin/env python3

import sys

def print_square(image, point, vector):
    rows, cols = len(image), len(image[0])
    r, c = point
    r_, c_ = vector

    square = [['.' for col in range(cols)] for row in range(rows)]

    for i in range(4):
        r, c = r + r_, c + c_

        square[r][c] = '#'

        # rotate vector clockwise by 90 degrees
        r_, c_ = c_, -r_

    for row in square:
        print("".join(row))

def check_square(image, point, vector):
    rows, cols = len(image), len(image[0])
    r, c = point
    r_, c_ = vector

    for i in range(4):
        r, c = r + r_, c + c_

        #print(f" {point}: checking validity of {r}, {c}")
        if not (0 <= r < rows and 0 <= c < cols):
            return False

        if image[r][c] == '.':
            return False

        # rotate vector clockwise by 90 degrees
        r_, c_ = c_, -r_

    return True

def check_point(image, point):
    r, c = point

    rows = len(image)
    cols = len(image[0])

    squares = 0
    for r_ in range(r, rows):
        for c_ in range(c+1, cols):
            vector = (r_ - r, c_ - c)

            #print(f"(check_point) {r},{c} and {vector[0]},{vector[1]}")

            if check_square(image, point, vector):
                #print(f"found: {point}, {vector}")
                #print_square(image, point, vector)
                squares += 1

    return squares

lines = sys.stdin.readlines()
lines = map(lambda line: line.strip(), lines)
lines = list(lines)

rows = len(lines)
cols = len(lines[0])
side_max = min(rows, cols) - 1

'''
for r in range(rows):
    for c in range(cols):
        if lines[r][c] == '#':
            lines[r][c] = True
        else:
            lines[r][c] = False
'''

squares = 0

# part 1
'''
for s in range(1, side_max + 1):
    for r in range(rows - s):
        for c in range(cols - s):
            sq = check_point(lines, (r, c), s)
            #print(f"check_square({r}, {c}, {s}) = {sq}")
            if sq:
                squares += 1
'''

# part 2
for r in range(rows):
    for c in range(cols):
        sq = check_point(lines, (r, c))
        #print(f"check_point({r}, {c}) = {sq}")
        squares += sq

print(squares)
