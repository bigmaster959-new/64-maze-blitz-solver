[![64-Maze Blitz: Fastest Python Solver Wins](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![Rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/bigmaster959-new/64-maze-blitz-solver/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![Reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/bigmaster959-new/64-maze-blitz-solver/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

# 64-Maze Blitz Solver

A fast Python 3.13 maze solver for the [64-Maze Blitz: Fastest Python Solver Wins](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) competition on make.fun.

## What it does

Reads a batch of up to 64 mazes and writes the fewest 4-directional steps from `S` to `E` for each, or `-1` if unreachable.

- Input: one case file `/input/<id>.in` — first line `T` (1–64), then per maze `R C` (2–120 each) followed by `R` rows of `.`, `#`, `S`, `E`.
- Output: one case file `/output/<id>.out` — `T` lines, one integer per maze.
- Time cap: 0.75 s wall per test, Python start included.

## How it is fast

Bidirectional breadth-first search over a flat padded grid:

- The grid is one `bytearray` padded with walls, so neighbours never need bounds checks and the search can never wrap around an edge.
- Both ends (`S` and `E`) expand layer by layer; each step expands the smaller frontier, so the work stays close to the shorter side of the search.
- It stops at the first layer where the two sides meet and returns the smallest meeting distance of that layer, which is the shortest path.
- Input is parsed as bytes with a single `split()` and a 256-byte translate table; `S`/`E` are found with `bytes.find`. No per-cell Python objects, no dicts, no sets.

Measured on this machine (Python 3.12, solve-only, best of 5):

| Test | Result | Time |
| --- | --- | --- |
| ex1-brief (2 mazes) | correct | 0.0 ms |
| ex2-edges (15 mazes) | correct | 0.7 ms |
| p1-practice (40 mazes, ~212,000 cells) | correct | 54.4 ms |
| Stress set (70 mazes incl. 120×120 open, serpentine, sealed pockets, dense, braided) | agrees with reference BFS on all 70 | 189.2 ms total vs 424.2 ms for a plain BFS reference (2.24× faster) |

End to end (file I/O, interpreter start included) on the practice test: **123.6 ms**, against the reference's 0.19–0.22 s on the same test.

## Run it

```sh
python3 main.py
```

It reads `/input/<id>.in` and writes `/output/<id>.out` for every case file found there. If `/input` holds no case file, it reads one case from stdin and writes the answers to stdout (handy for local testing).

## Files

- `main.py` — the solver (stdlib only, Python 3.13).
- `README.md` — this file.
- `LICENSE` — MIT.
- `.makefun/owner.json` — make.fun ownership proof.

## License

MIT. See [LICENSE](LICENSE).
