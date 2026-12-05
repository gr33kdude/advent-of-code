#!/usr/bin/env python3

def compress(s):
    assert len(s) > 0
    # assume s is fully known
    idx = 0
    c = s[idx]

    for (i, ch) in enumerate(s):
        idx = i % len(c)

        if ch != c[idx]:
            if i > idx:
                c = s[:i+1]
            else:
                c += ch

    return c

def test(s):
    c = compress(s)

    print(f"{s} ({len(s)}) --> {c} ({len(c)})")
    return c

def tests():
    test("rgbrgb")
    test("rrrrrr")
    test("rbrb")
    test("rbrbr")
    test("rbrbg")


lines = sys.stdin.readlines()
lines = map(lambda line: line.strip(), lines)
for line in lines:
    # wildcards at end don't influence compressed length
    line = line.rstrip("?")
    if "?" in line:
        continue

    # determine all possible permutations

    # compress permutation
    # pick minimum
