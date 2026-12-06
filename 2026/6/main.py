#!/usr/bin/env python3

import sys
import math

lines = sys.stdin.readlines()
lines = map(lambda line: line.strip(), lines)

edges = {}
for line in lines:
    vertex, rest = line.split("-")
    rest = rest.split(",")

    vertex = int(vertex)
    rest = list( map(int, rest) )

    # populate connections
    for edge in rest:
        edges.setdefault(vertex, set()).add(edge)
        edges.setdefault(edge, set()).add(vertex)

N = int( math.sqrt( len(edges.keys() )))
grid = [[ None for _ in range(N) ] for _ in range(N) ]

# find 4 corners
corners = []
for vertex, cxns in edges.items():
    if len(cxns) == 2:
        corners.append(vertex)
    

def common(edges, a, b):
    return edges[a] & edges[b]

def place(grid, edges, corners, q, N):
    while len(q) > 0:
        r, c = q.pop()

        if r == 0 and c == 0:
            vertex = corners.pop()
            grid[r][c] = vertex

            down = edges[vertex].pop()
            edges[down].remove(vertex)
            grid[r+1][c] = down

            right = edges[vertex].pop()
            edges[right].remove(vertex)
            grid[r][c+1] = right

            assert len(edges[vertex]) == 0

            q.append( (r, c+1) )
            q.append( (r+1, c) )

            continue

        vertex = grid[r][c]
        if len(edges[vertex]) == 0:
            # skip vertices that have been placed before
            continue

        print( f"vertex: {vertex}, edges: {edges[vertex]}" )
        #assert len(edges[vertex]) <= 2

        if c < N-1:
            if r == 0:
                assert len(edges[vertex]) == 1
                comm = edges[vertex][0]
                comm = edges[vertex].pop()
            else:
                neighbor = grid[r-1][c+1]
                comm = common(edges, vertex, neighbor)
            grid[r][c+1] = comm
            edges[vertex].remove(comm)
            edges[comm].remove(vertex)

            q.append( (r, c+1) )

        if r < N-1:
            grid[r+1][c] = edges[vertex].pop()

            q.append( (r+1, c) )

q = [ (0, 0) ]
place(grid, edges, corners, q, N)

print(grid)
