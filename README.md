[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/oy-builds/64-maze-blitz-20261209/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/oy-builds/64-maze-blitz-20261209/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

# 64-Maze Blitz — Fastest Python Solver

A fast, exact shortest-path solver for batches of grid mazes, written for the
make.fun bounty "64-Maze Blitz: Fastest Python Solver Wins".

## Approach

For each maze the solver builds one flat grid padded with a one-cell wall
border, so neighbours never need bounds checks and rows never run together.
Walls are folded into the visited array up front with a single C-level
`bytes.translate`, so the BFS inner loop needs only one check per neighbour
instead of a wall test plus a visited test. Search is a plain layer-by-layer
breadth-first search over flat integer cell indices in a single queue list
with a head pointer (no deque, no coordinate tuples, no dicts or sets), which
keeps per-cell work minimal and the distance exact. Input is read once as
bytes and split on newlines; answers are written as one integer per line to
`/output/<id>.out`.

On the public practice test (40 mazes, ~212,000 cells) it runs in about
0.065 s wall time on this machine, including Python start-up, well inside the
0.75 s per-test cap. A bidirectional BFS variant was tried and measured
slower on the same practice test, so the plain BFS above is what ships.

## Usage

The grader runs `python3 main.py`; it reads the single batch file in
`/input/` and writes answers to `/output/<id>.out`.
