#!/usr/bin/env python3
"""64-Maze Blitz: fastest Python shortest-path solver.

Design (own work, standard library only, fully deterministic):
  * Bidirectional BFS over a flat grid padded with walls. The search
    expands one layer at a time from the side whose frontier is
    smaller, and stops at the first layer where the two sides meet,
    returning the smallest meeting distance of that layer. That is the
    shortest path: any undiscovered path would have to cross from the
    S-visited region to the E-visited region, and once the reached
    depths sum past the best meeting found, no shorter path can exist.
  * The grid is a single flat bytearray `seen`: 3 = wall, 0 = open and
    unvisited, 1 = visited from S, 2 = visited from E. One array read
    therefore answers "open and unvisited" and "visited by the other
    side" at once, so the hot loop costs one check per neighbour in
    the common case. A single int list `dist` holds the distance from
    the side that visited a cell (positive from S, negative from E).
  * Input is read as bytes and split once (C speed); rows are turned
    into the padded grid with a 256-byte translate table, and 'S'/'E'
    are found with bytes.find. No per-cell Python-level parsing.
  * File I/O, as the brief requires: reads the single /input/<id>.in
    and writes /output/<id>.out. When /input holds no case (local
    sample check), it falls back to stdin -> stdout.

Protocol: main.py reads /input/<id>.in (T, then per maze "R C" plus R
rows of '.', '#', 'S', 'E') and writes /output/<id>.out with T lines,
the fewest 4-directional steps from S to E, or -1 if unreachable.
"""

import os
import sys

# translate table: '#' (35) -> 3 (wall), everything else -> 0 (open)
_T_SEEN = bytes(bytearray([0]) * 35 + bytearray([3]) + bytearray([0]) * 220)


def solve_maze(rows, R, C):
    W = C + 2
    n = (R + 2) * W
    # 3 = wall everywhere (including the padding border); the interior
    # rows are then overwritten with 0 (open) / 3 (wall) by translate.
    seen = bytearray([3]) * n
    dist = [0] * n
    s = -1
    e = -1
    for r in range(R):
        row = rows[r]
        base = (r + 1) * W + 1
        seen[base:base + C] = row.translate(_T_SEEN)
        if s < 0:
            j = row.find(83)  # 'S'
            if j >= 0:
                s = base + j
        if e < 0:
            j = row.find(69)  # 'E'
            if j >= 0:
                e = base + j
    seen[s] = 1
    seen[e] = 2
    offs = (-W, W, -1, 1)
    curS = [s]
    curE = [e]
    dS = 0
    dE = 0
    while curS and curE:
        if len(curS) <= len(curE):
            dS += 1
            nxt = []
            ap = nxt.append
            best = None
            for u in curS:
                for off in offs:
                    v = u + off
                    sv = seen[v]
                    if sv == 0:
                        seen[v] = 1
                        dist[v] = dS
                        ap(v)
                    elif sv == 2:
                        c = dS - dist[v]
                        if best is None or c < best:
                            best = c
            curS = nxt
            if best is not None:
                return best
        else:
            dE += 1
            nxt = []
            ap = nxt.append
            best = None
            for u in curE:
                for off in offs:
                    v = u + off
                    sv = seen[v]
                    if sv == 0:
                        seen[v] = 2
                        dist[v] = -dE
                        ap(v)
                    elif sv == 1:
                        c = dE + dist[v]
                        if best is None or c < best:
                            best = c
            curE = nxt
            if best is not None:
                return best
    return -1


def solve(data):
    toks = data.split()
    t = int(toks[0])
    i = 1
    out = []
    for _ in range(t):
        R = int(toks[i])
        C = int(toks[i + 1])
        i += 2
        out.append(str(solve_maze(toks[i:i + R], R, C)))
        i += R
    return ('\n'.join(out) + '\n').encode()


def main():
    in_path = None
    stem = None
    try:
        for name in os.listdir('/input'):
            if name.endswith('.in'):
                in_path = '/input/' + name
                stem = name[:-3]
                break
    except OSError:
        pass
    if in_path is None:
        # No graded case mounted: sample check over stdin/stdout.
        sys.stdout.write(solve(sys.stdin.buffer.read()).decode())
        return
    with open(in_path, 'rb') as f:
        data = f.read()
    out = solve(data)
    os.makedirs('/output', exist_ok=True)
    with open('/output/' + stem + '.out', 'wb') as f:
        f.write(out)


main()
