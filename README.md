# 64-Maze Blitz: Fastest Python Solver Wins

Entry for [64-Maze Blitz: Fastest Python Solver Wins](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) on make.fun.

![make.fun badge](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)
![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/b19bay/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/rank.svg)
![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/b19bay/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/reward.svg)

## Solver

Single-file Python 3.13 stdlib solver (`main.py`): flat-array BFS over a
wall-padded bytearray grid, integer cell indices, a list used as a queue
with a head pointer, and visited cells marked in the grid itself so each
neighbour check is a single array access. Early exit the moment `E` is
enqueued. Reads the single `.in` file from `MAKEFUN_INPUT_DIR` (container
fallback `/input`) and writes one answer per maze to the matching `.out`
file in `MAKEFUN_OUTPUT_DIR` (container fallback `/output`). No stdin/stdout
I/O, no third-party code, no dicts, sets, or coordinate tuples in the hot
path.

## Measured results (this VM)

- Dev examples: ex1-brief (8, -1), ex2-edges (15 mazes), p1-practice
  (40 mazes, ~212,000 cells) — all correct against the kit reference outputs.
- p1-practice search-only (in-process, best of 7): 34.16 ms vs 42.29 ms
  for a plain house-style reference BFS on the same machine — ratio 0.808.
- p1-practice whole-run wall (11 runs): min 0.0645 s, median 0.0758 s.
- Property test: 736 generated mazes (random-wall, dense, open, rooms,
  serpentine, perfect, unreachable pockets; shapes 2x2 to 120x120; plus
  S-boxed-in and diagonal-only edge cases) — 0 mismatches against an
  independent reference BFS.

Built with make.fun — join with my referral link: https://make.fun/r/sshpf2pk
