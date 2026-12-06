#!/usr/bin/env python3

import sys

sym = "roygbv"

def compress(s):
    M = len(s)
    m = max(1, len(set(s) - {'?'}))

    c = s[:]
    min_step = M
    for step in reversed(range(m, M)):
        t = s[:]

        works = True
        for i in range(M-step):
            if t[i] == '?':
                t = t[:i] + t[i + step] + t[i+1:]
            elif t[i + step] == '?':
                t = t[:i + step] + t[i] + t[i + step + 1:]
            elif t[i] != t[i + step]:
                works = False

        #print(f"[{step}] ", end="")
        if works:
            #print(f"{t}")
            c = t[:]
            min_step = step
        else:
            #print(f"-"*M)
            pass

    # replace all ? with corresponding character
    for i in range(M-1, min_step-1, -1):
        if c[i-min_step] == '?':
            c = c[:i-min_step] + c[i] + c[i-min_step+1:]

    return c

def compress_known(s):
    assert len(s) > 0
    idx = 0
    c = s[idx]

    for (i, ch) in enumerate(s):
        idx = i % len(c)

        if ch != c[idx]:
            if ch == c[0]:
                c = s[:i]
            elif i > idx:
                c = s[:i+1]
            else:
                c += ch

    return c

def compress_known_2(s):
    Ls = len(s)
    assert Ls > 0

    for i in range(1, Ls):
        c = s[:i]
        t = c * (Ls // len(c) + 1) 
        t = t[:Ls]

        if t == s:
            return c

    return s

def test(s):
    c = compress_known_2(s)

    print(f"{s} ({len(s)}) --> {c} ({len(c)})")
    return c

def tests():
    test("vovv")

def verify(uncompressed, compressed):
    U = len(uncompressed)
    C = len(compressed)
    if U < C:
        return False

    assert U >= C

    for i in range(U):
        j = i % C
        if uncompressed[i] == "?":
            continue
        if uncompressed[i] != compressed[j]:
            return False

    return True

lines = sys.stdin.readlines()
lines = map(lambda line: line.strip(), lines)

compressed = []
for line in lines:
    #print(f"ORIG: {line}")
    # wildcards at end don't influence compressed length
    #line = line.rstrip("?")

    wild = compress(line)
    m = len(line)+1
    best_comp = None
    for ch in sym:
        c = wild.replace("?", ch)
        comp = compress_known_2(c)

        if not verify(wild, comp):
            print(f"FAIL!! {wild} != {comp}")

        if len(comp) < m:
            m = len(comp)
            best_comp = comp

    print(f"{line} | {wild} | {best_comp}")
    compressed.append(best_comp)
    
    if not verify(line, best_comp):
        print(f"FAIL!! {line} != {best_comp}")

print(sum(map(len, compressed)))
