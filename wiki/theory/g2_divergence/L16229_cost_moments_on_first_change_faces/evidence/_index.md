---
name: theory/g2_divergence/L16229_cost_moments_on_first_change_faces/evidence
desc: |
  Exact moments on every first-change face for 11 through
  18 free or prescribed bits, and a two-list count at 24.
tags: []
sources: []
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/g2_divergence/L16229_cost_moments_on_first_change_faces/evidence

[[theory/g2_divergence/L16229_cost_moments_on_first_change_faces/_index|..]]

[[theory/g2_divergence/L16229_cost_moments_on_first_change_faces/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L16229_cost_moments_on_first_change_faces/evidence/main.py
~~~

The main run takes a few minutes with four threads and a C++17
compiler supporting unsigned 128-bit integers. The quick run
(`--quick`) stops the cost calculation at 13 bits. Both use
Python integers for the 24-bit histogram and rational moments.

The verifier lifts all mixed prefixes and tabulates six dates
per step. A start at date $k$ is below $9^k<2^{58}$ for
$k\le18$. A limb times $9^6$ plus a carry fits in 128 bits,
and each new date adds at most one bit. The largest possible
cost is bounded by $42\cdot2^{17}$. Seven fixed words at each
size are also checked at two horizons directly from the inverse
sum with one date per step.

At 256 dates the check includes the Walsh signs on every face
and the margins and least costs at 11, 12, and 13 bits. At
$2^{k-1}$ and $2^{k-2}$ it compares all variances with the two
thresholds. It checks the exact and rounded values of the card,
including the three fourth moments.

The limits require the [[theory/g2_divergence/L16229_cost_moments_on_first_change_faces/_proof|proof]].
