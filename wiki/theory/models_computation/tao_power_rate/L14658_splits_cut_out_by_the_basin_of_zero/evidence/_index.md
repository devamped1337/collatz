---
name: theory/models_computation/tao_power_rate/L14658_splits_cut_out_by_the_basin_of_zero/evidence
desc: |
  Exact checks of the closed form for the elements that reach
  zero and of the point constructed from a prefix. On six lists
  the splits cut out by a grid of points are the splits found
  by enumerating prefixes.
tags: []
sources: []
created: 2026-12-24T11:11:23Z
updated: 2026-12-24T11:12:57Z
---

# theory/models_computation/tao_power_rate/L14658_splits_cut_out_by_the_basin_of_zero/evidence

[[theory/models_computation/tao_power_rate/L14658_splits_cut_out_by_the_basin_of_zero/_index|..]]

[[theory/models_computation/tao_power_rate/L14658_splits_cut_out_by_the_basin_of_zero/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14658_splits_cut_out_by_the_basin_of_zero/evidence/main.py
~~~

Allow two minutes. With `--quick` the ranges are smaller and the run
takes a few seconds. The program uses Python integers and fractions
and the repository checker. It reads no data. The random lists come
from fixed seeds.

**The elements that reach zero.** For $t\le12$ the elements of
$\mathbb Z[1/3]$ with $T^tx=0$ are built backward from $0$ and
compared with the $2^t$ sums of clause (a). For each sum with
$t=12$ the dates of the odd sites, the first visit to $0$ and the
reduced denominator are checked.

**From a prefix to a point.** The lists are six fixed ones, 40 random
lists of three to five integer maps, and 40 random lists of three or
four maps with exponents from $-2$ to $2$ and intercepts of
denominator $1$, $3$ or $9$. For each split that is the exact
partition at some prefix of length at most 11 the program forms the
point $u$ of clause (c) and checks that the indices whose images
reach $0$ are one side of the split.

**The two sides of (b).** For the six fixed lists the program computes
the splits cut out by the points $n/3^e$ with $|n|\le1000$ and
$e\le4$, and the attainable splits at prefixes of length at most 14.
The two sets are equal. They hold two of the three splits for
$v,3v+1,9v+4$ and for $v,3v+2,9v+8$, five of the seven for
$v,v+1,3v+1,3v+4$, and all splits of the other three lists.

The step from a point to an attainable split, and the statements for
all lists and all points, rest on the
[[theory/models_computation/tao_power_rate/L14658_splits_cut_out_by_the_basin_of_zero/_proof|proof]]. The equality of the two
sets on six lists does not test splits that appear only at long
prefixes.
