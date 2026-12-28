---
name: theory/models_computation/tao_power_rate/L16147_critical_window_marks/evidence
desc: |
  Iterate every offset of small windows at three lifts. Check
  the first crossing and the common phase. Compare the two
  Pfaffian expansions on every subset of a finite grid.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16147_critical_window_marks/evidence

[[theory/models_computation/tao_power_rate/L16147_critical_window_marks/_index|..]]

[[theory/models_computation/tao_power_rate/L16147_critical_window_marks/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16147_critical_window_marks/evidence/main.py
```

Append `--quick` for the smaller ranges. Both modes use integers
and take a few seconds or less.

For every $0\le r<2^m$, offset $0\le i<2^L$ and unread quotient
$v=1,5,2^{63}+17$, iterate $2^m v+r+i$ through $m$ steps.
Use $3^{J_t}2^L\le2^t$ to detect the first crossing and bound
the site there. Recover the displacement in
[(5)](../_proof.md), test that the count and displacement agree
across all three lifts, and recompute the site for every possible
bottom exponent of the grid. Crossing counts include all lifts.
Wraps count pairs with $r+i\ge2^m$ before lifting.

| Mode | $m$ | $L$ | Crossings | Wraps | Grid cells $n$ |
| --- | --- | --- | --- | --- | --- |
| Quick | 5 | 3 | 168 | 28 | 4 |
| Full | 8 | 4 | 2208 | 120 | 8 |

For the Pfaffian test use the two integer lists
$(n+2-i)^3$ and $2^{n^2-i^2}$ at $i=0,\ldots,n$. Divide
conceptually by the initial value to normalize the zeroth
entry to one. For every subset of cells, including adjacent
ones with repeated endpoints, expand the paired-end matrix
in (7) by its first row. Compare inclusion and exclusion of
these values to the Pfaffian of the mixed differences (9) at
unit spacing. Clear denominators with one factor of the initial
value per chosen pair. These are algebraic tests of the signs
and normalization. The lists are arbitrary data for these
identities. They do not model Brownian transition probabilities.

The checks do not verify the limit laws, the grid coverage
estimate or the imported Subspace Theorem.
