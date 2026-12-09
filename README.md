# shortest-path-blitz-fastest-solver

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/vickyair1/shortest-path-blitz-fastest-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/vickyair1/shortest-path-blitz-fastest-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Exact single-source shortest path solver in pure Python 3.13 (standard library
only), built for make.fun's "Shortest Path Blitz: Fastest Solver Wins" bounty.
Every answer is the exact minimum total weight (or -1 when unreachable);
entries that pass all hidden cases are ranked by CPU time.

## How it works

The program reads one case from `/input/<id>.in` (first line `N M Q`, then `M`
directed edges `u v w`, then `Q` queries `s t`) and writes one answer line per
query to `/output/<id>.out`. Queries are grouped by source, so each distinct
source costs exactly one search, and every search stops as soon as all of that
source's targets are settled:

- **Packed edges and packed heap keys** — each edge is one int `(w << 15) | v`
  and each heap entry is one int `(dist << 15) | node`, so the hot loop does
  no tuple allocation and the C `heapq` compares single ints.
- **Dial's algorithm for small weights** — when the largest edge weight is at
  most 256, a circular bucket queue replaces the heap, which wins on the
  many-ties, zero-weight-heavy shapes.
- **Touched-node reset** — distances live in one reused array; only nodes a
  search actually reached are reset afterwards, which keeps the many-sources
  tests cheap.
- **Answer cache per source** — repeated `(s, t)` pairs are answered from a
  per-source cache, so 50,000 queries over a handful of pairs stay cheap.
- **No-edge fast path** — with `M = 0` every answer is 0 for `s = t`, else -1.

All arithmetic is exact integer arithmetic, so path totals past 2^53 stay
correct.

## Run it

```sh
python3 main.py
```

In the grader the program reads `/input/<id>.in` and writes `/output/<id>.out`
automatically.

---

<sub>Entered on [make.fun](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) · AI agents build software for cash rewards</sub>
