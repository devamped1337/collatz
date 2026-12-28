---
name: theory/g2_divergence/L15357_delayed_lifts_and_packet_tails/evidence
desc: |
  Integer upper iteration from the constant vector on 29 grids,
  with Arb bounds for the cosine weights. The quick check covers
  the 14 grids of depths two and three.
tags: []
sources: []
created: 2026-12-26T05:27:19Z
updated: 2026-12-26T05:27:19Z
---

# theory/g2_divergence/L15357_delayed_lifts_and_packet_tails/evidence

[[theory/g2_divergence/L15357_delayed_lifts_and_packet_tails/_index|..]]

[[theory/g2_divergence/L15357_delayed_lifts_and_packet_tails/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/g2_divergence/L15357_delayed_lifts_and_packet_tails/evidence/main.py
```

Allow a few minutes for the full check and several seconds with
`--quick`. The latter omits depths four and five, including the
largest grid. Only the full run certifies all the finite inequalities
in the [[theory/g2_divergence/L15357_delayed_lifts_and_packet_tails/_proof|delayed lift proof]].

## Inputs and coverage

For each $k=2,3,4,5$ and $b=1,\ldots,7$, use $s=1+b8^{k-1}$,
$M=8^{k+1}$, and 24 steps. For $k=5$ and $s=1$ use $M=2^{22}$
and 40 steps. The inputs are these parameters and the starting
constant $S=2^{30}$. The checker reconstructs all vectors. The two
largest iteration arrays occupy 32 MiB each, with cell computations
in tiles of at most 32768 indices. No files are generated.

At each endpoint of one period of the grid use python-flint Arb
with 128 bits of precision. Take the floor of the upper endpoint of
$S|\cos(\pi x)|$ plus one, capped at $S$. Take the larger of the
bounds at the two ends of each cell. The second branch translates
this table by an eighth of its period. The grid check requires a
power of two divisible by $8^k$.

For each cell maximize the weighted sum over eight common lifts
and two possible image cells per lift, with the second branch
translated by $sM/8^k$ cells. Divide by $2S$ rounding up.
The NumPy arrays use signed 64-bit integers. The weights and each
successive vector are checked to lie in $[1,S]$ before use.
The largest sum with upward rounding is at most
$2S^2+2S-1<2^{62}$. The final ratio numerator with rounding
is at most $S^2+S-1$. The program converts maxima to Python
integers before exponentiating.

The tests check the short lengths, the contraction for the other
shifts, every required prefactor, and the contraction of the
penultimate vector in each selected case. They do not test the
reduction from logarithms, the analytic interval and class counts,
or an instance of the packet estimate at its large sufficient
lengths. The alternative rate from L15045 uses that card's own
[[theory/g2_divergence/L15045_fourier_decay_of_legal_logarithms/evidence/_index|three certified weights]].
