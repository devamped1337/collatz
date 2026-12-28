---
name: theory/models_computation/tao_power_rate/L16048_final_gaps_of_neighbors/evidence
desc: |
  Replay all 1458 parent lifts for the branch inequality.
  Check the rational pair, its integer lifts, and the signed
  sums on explicit examples.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16048_final_gaps_of_neighbors/evidence

[[theory/models_computation/tao_power_rate/L16048_final_gaps_of_neighbors/_index|..]]

[[theory/models_computation/tao_power_rate/L16048_final_gaps_of_neighbors/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16048_final_gaps_of_neighbors/evidence/main.py
```

The [program](main.py) uses exact integers, the repository
tools, and no external data. Allow a few seconds. Both modes
compute all 32 rounded weights by comparison of 25th powers.
They generate every row through 13 from the recurrence in
[Section 3](../_proof.md), reducing the inverse child modulo
729 only after division by three. They check the extrema
516906 and 2261009, the minimum gain 4314, and the outgoing
inequality for every lift individually. The tree count
uses this finite computation.

The full run tests (1) for every first start from 1 through
4096 and depths 1 through 14. Of the 20333 tests with equal
dates, 865 have different endpoints. With `--quick` the
ranges end at 512 and 7, respectively, giving 1056 equal
dates and 37 different endpoints.

Both modes also replay the two rational seeds. For integer
examples choose the least positive odd site after $z$ making
the chosen first gap $a$ compatible with (4). The table
lists the results at $X=2^B$. The two visit columns give
the first odd indices at one.

| $n$ | $a$ | $B$ | $N$ | First | Second | Signed sum |
| --- | --- | --- | --- | --- | --- | --- |
| 28 | 256 | 310 | 1493 | 135 | 1342 | 294 |
| 29 | 512 | 568 | 2737 | 149 | 2713 | 627 |
| 40 | 512 | 588 | 2833 | 191 | 2644 | 600 |
| 52 | 1024 | 1126 | 5426 | 228 | 5377 | 1261 |

Quick mode uses the first two rows. These examples test
the boundary construction, a long gap, and the actual
length bits. Their depths exceed the range for the lower
count in (3). They do not test the asymptotic or the
choice of two gaps in a prescribed octave.
