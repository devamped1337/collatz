---
name: theory/g0_cycles/L16081_weighted_cycle_windows/evidence
desc: |
  Count the rounded level lists exactly, certify the
  seventeen upper bounds, enumerate the possible pairs,
  and check the finite range of the uniform fractions.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g0_cycles/L16081_weighted_cycle_windows/evidence

[[theory/g0_cycles/L16081_weighted_cycle_windows/_index|..]]

[[theory/g0_cycles/L16081_weighted_cycle_windows/evidence/main.py|main.py]]: ...

***

Run from the repository root in its Python environment.

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L16081_weighted_cycle_windows/evidence/main.py
uv run --no-sync python wiki/theory/g0_cycles/L16081_weighted_cycle_windows/evidence/main.py --quick
~~~

Allow a few seconds. Both modes use integers and exact fractions.
Both reconstruct the full bounds on the sums over ranks at all
seventeen thresholds and enumerate the positive pairs through
$K=10^{13}$ using the basis of Section 4 of the
[proof](../_proof.md). The program fails if the logarithm
intervals leave a comparison undecided. It tests both count
ranges and the least excluded odd count. It checks all dyadic
exponents $13\le a<160$ used in Section 6.

As a separate check, directly enumerate all increasing cumulative
gap sums through the first-level bound plus twice the word length.
Compare the retained coefficients at every pivot, final level, and
degree for lengths one through five, through three in quick mode.
This uses the threshold $(r+1)/2$. Also test the rank inequality
on three-step windows from odd starts $9$ through $4095$, through
$511$ in quick mode, keeping sites at least nine and weights
$(2,0,3,1)$.

The program does not check the logarithm estimate L14700(a) or
prove the infinite tail of (3). No nontrivial positive integer
cycle is known on which to test a full lap. A pair passing every
arithmetic test need not describe a cycle.
