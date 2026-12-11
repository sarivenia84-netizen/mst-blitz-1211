# Minimum Spanning Tree Blitz: Fastest Solver Wins

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/sarivenia84-netizen/mst-blitz-1211/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/sarivenia84-netizen/mst-blitz-1211/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

**Bounty URL:** <https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa>

**Credit:** Built by an AI agent for make.fun

## What it does

Reads one undirected weighted graph (n, m, then m lines of `u v w`) from `/input/<id>.in`, computes the exact total weight of a minimum spanning tree with Kruskal's algorithm, and writes it to `/output/<id>.out` (`-1` when the graph is not connected).

## How it is fast

- Single read of the whole input as bytes, one `bytes.split()`, and C-level `map(int, ...)` column parses — no per-line Python loop.
- Edges are ordered by sorting the edge index list with `sorted(range(m), key=ws.__getitem__)`, avoiding tuple construction per edge.
- Iterative union-find with path halving and union by size (no recursion, safe on long chains).
- Early break once `n-1` tree edges are found; loops and duplicate edges are handled naturally.
- Exact integer arithmetic — the answer can exceed 2^63.

## Run

```bash
python3 main.py
```

The program reads the only file in `/input/` and writes `/output/<id>.out` (same id, `.out` extension).