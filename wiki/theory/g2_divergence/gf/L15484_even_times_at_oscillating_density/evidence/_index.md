---
name: theory/g2_divergence/gf/L15484_even_times_at_oscillating_density/evidence
desc: |
  Exact coefficient and cancellation identities for the even-time
  series on all ten-step shortcut parity words.
tags: []
sources: []
created: 2026-12-26T08:27:50Z
updated: 2026-12-26T08:27:50Z
---

# theory/g2_divergence/gf/L15484_even_times_at_oscillating_density/evidence

[[theory/g2_divergence/gf/L15484_even_times_at_oscillating_density/_index|..]]

[[theory/g2_divergence/gf/L15484_even_times_at_oscillating_density/evidence/main.py|main.py]]: ...

***

Run from the repository root with

```sh
uv run --no-sync python wiki/theory/g2_divergence/gf/L15484_even_times_at_oscillating_density/evidence/main.py
```

or add `--quick`. Both modes take about a second or less.

Take the first $h=10$ shortcut steps from each positive start
through $2^h$, with $h=7$ in quick mode. The program counts distinct
patterns of even departures to check complete coverage. It builds
$D$ from the ordered list of dates and $G,W$ from earlier even
counts and states. It tests both coefficient relations of
[the proof, (1)](../_proof.md) in integers. Writing $D_n,W_n$
for the coefficients, it checks the exact truncation at $2/3$
after clearing denominators,
$$
 3^hW_0+\sum_{0\le n<h}2^n3^{h-1-n}D_n=2^h W_h.
$$
This tests the indexing and the power of two in the remainder.
The computations use no assumption about escape. They cannot
test a known instance of a nonrepeating positive shortcut orbit,
certify a natural boundary, or exclude a differential equation.
