# Tiny Maze Shortest Path

[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d)

Entry by [cryoras](https://github.com/cryoras) (`makefun-tiny-maze-dec17`) for the make.fun bounty above: exact 4-direction shortest path from `S` to `E` (or `-1`) for each ASCII maze, in the fewest Python bytes.

`main.py` (Python 3.13, standard library only) reads the sole `/input/<id>.in` file (`MAKEFUN_INPUT_DIR` overrides the directory), runs a breadth-first search over each maze flattened into one string, and writes one integer per line to `/output/<id>.out` (`MAKEFUN_OUTPUT_DIR` overrides). Sample input with answers `5` and `-1` passes; see the bounty brief for the format.
