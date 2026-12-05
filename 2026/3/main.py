#!/usr/bin/env python3

import sys
import math
import itertools

def add(a, b):
    return (a[0] + b[0], a[1] + b[1])

def sub(a, b):
    return (a[0] - b[0], a[1] - b[1])

def dot(a, b):
    x1, y1 = a
    x2, y2 = b

    return x1*x2 + y1*y2

def mag2(p):
    x, y = p
    return x*x + y*y

def mag(p):
    return math.sqrt(mag2(p))

def distance2(a, b):
    x1, y1 = a
    x2, y2 = b
    return (x2-x1)**2 + (y2-y1)**2

def distance(a, b):
    return math.sqrt( distance2(a, b) )

def enumerate_trees(image):
    rows, cols = len(image), len(image[0])

    trees = []
    for r in range(rows):
        for c in range(cols):
            if image[r][c] == '#':
                trees.append( (r, c) )

    return trees

def algo1_are_points_square(a, b, c, d):
    points = set( [a, b, c, d] )
    lengths = set()
    for (i, j) in itertools.combinations(points, 2):
        # avoid sqrt as it's not necessary when comparing
        distance = distance2(i, j)

        if distance not in lengths:
            if len(lengths) == 2:
                return False
            lengths.add(distance)

    return len(lengths) == 2

def algo1_check_combinations(trees):
    squares = 0

    for (a, b, c, d) in itertools.combinations(trees, 4):
        if algo1_are_points_square(a, b, c, d):
            squares += 1

    return squares

def algo2_last_point(a, b, c):
    # convert arbitrary points to vectors between points
    A = (a[0] - b[0], a[1] - b[1])
    B = (b[0] - c[0], b[1] - c[1])
    C = (c[0] - a[0], c[1] - a[1])

    '''
    A, B, C = map(lambda a, b: (a[0]-b[0], a[1]-b[1]),
                  [a, b, c])
    '''
    vectors = [A, B, C]

    #print(f" points: {a}, {b}, {c}, vectors: {A}, {B}, {C}")

    # sort points by magnitude, largest first
    vectors = sorted(vectors, key=mag2, reverse=True)
    diag  = vectors[0]
    sides = vectors[1:]

    # vector distance check (in a square, two lengths should be equal,
    # diagonal should be longer by exactly sqrt(2)). Note: since we are
    # comparing squared magnitudes, use 2 instead of sqrt(2)
    if (mag2(sides[0]) - mag2(sides[1])) > eps:
        return None

    #print("equal sides")

    if (mag2(diag) - mag2(sides[0])*2) > eps:
        return None

    #print("sides and diag check")
    
    # if dot product is not zero; use epsilon to account for possible floats
    if dot(sides[0], sides[1]) > eps:
        return None

    #print("right triangle")

    # determine 4th point (in square) defined by other 3
    '''
    mM = max(mA, mB, mC)
    corner = [x for x in [A, B, C] if mag2(x) == mM]
    assert len(corner) == 1
    corner = corner[0]

    sides = [x for x in [A, B, C] if mag2(x) != mM]
    assert len(sides) == 2
    '''
    
    corners = [ (A, c), (B, a), (C, b) ]
    corner = next(point for (vector, point) in corners if diag == vector)
    others = [point for (vector, point) in corners if diag != vector]

    last = sub( add(others[0], others[1]), corner)

    return last

def algo2_check_combinations(points):
    eps = 1e-40

    # look at all combos of 3 points
    # check if it could be the start of a square
    # 1) same distance
    # 2) dot product is 0
    #
    # resultant trio can only have 1 point as a 4th for a square
    # --> check if that point is in entire set

    squares = 0
    for (a, b, c) in itertools.combinations(trees, 3):
        last = algo2_last_point(a, b, c)
        if not last:
            continue

        #print(f"last point: {last}")

        # check if it's in original list
        if last in points:
            squares += 1

    # we will count all 4 points for each square, so reduce count accordingly
    return squares // 4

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
    rows, cols = len(image), len(image[0])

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

rows, cols = len(lines), len(lines[0])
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

'''
# part 1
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
        if lines[r][c] == '.':
            continue

        sq = check_point(lines, (r, c))
        #print(f"check_point({r}, {c}) = {sq}")
        squares += sq

print(squares)

'''
trees = enumerate_trees(lines)
print(f"points: {len(trees)}")
#sq2 = algo1_check_combinations(trees)
sq3 = algo2_check_combinations(trees)
print(sq3)
'''
