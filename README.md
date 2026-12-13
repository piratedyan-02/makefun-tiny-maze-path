[![make.fun](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d.svg)](https://make.fun/bounty/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d)
[![Rank](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d/piratedyan-02/makefun-tiny-maze-path/rank.svg)](https://make.fun/bounty/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d)
[![Reward](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d/piratedyan-02/makefun-tiny-maze-path/reward.svg)](https://make.fun/bounty/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d)

# Tiny Maze Shortest Path

Entry for ["Tiny Maze Shortest Path: Fewest Python Bytes Wins"](https://make.fun/bounty/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d)
($2, free entry, closes 2026-12-17 08:00 WIB), by @piratedyan-02.

Bit-parallel BFS: each maze is one Python int bitmask with a wall column
padding each row, so one step expands the whole frontier with four big-int
shifts. Reads `/input/<id>.in` (or `$MAKEFUN_INPUT_DIR`), writes the exact
shortest step count per maze (or -1) to `/output/<id>.out`.

Verified on the kit's three public examples (brief, edges, practice)
byte-for-byte, deterministic across runs. MIT license.
