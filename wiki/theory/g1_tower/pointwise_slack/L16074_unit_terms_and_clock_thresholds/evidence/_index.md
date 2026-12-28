---
name: theory/g1_tower/pointwise_slack/L16074_unit_terms_and_clock_thresholds/evidence
desc: |
  Reconstruct unit sums at three term counts per height
  and recover backward paths by forward iteration. Check
  the strict cutoff comparisons using integer powers.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g1_tower/pointwise_slack/L16074_unit_terms_and_clock_thresholds/evidence

[[theory/g1_tower/pointwise_slack/L16074_unit_terms_and_clock_thresholds/_index|..]]

[[theory/g1_tower/pointwise_slack/L16074_unit_terms_and_clock_thresholds/evidence/main.py|main.py]]: ...

***

From the repository root run
```sh
uv run --no-sync python wiki/theory/g1_tower/pointwise_slack/L16074_unit_terms_and_clock_thresholds/evidence/main.py
```
or add `--quick`. Both modes use exact integers and take
a few seconds or less.

For (a) the quick run uses $(P,\eta)=(128,1/2)$.
The full run adds $(512,1/5)$ and $(1024,1/50)$.
At each height the program uses the lower count, the
midpoint rounded down, and the upper count. It tests
the sums, the form of every unit term, the presence of
one, and the strict bound on the bank by integer powers.

For (b) both modes check the strict power comparisons
at $(g,k)=(5,631),(6,465)$ and that raising $k$ by
one reverses the sign of the slope in (2). This tests
only that formula. It does not show that any larger cutoff
works. From the backward constructions the program
recovers the binary clocks by forward division, checks
the bank and clock conditions, and tests (2) at
$\eta=1/100$. The quick run uses eight edges and the
full run uses 48. The latter also tests 32 edges at
$(1,1)$ and $(7,13)$.

These samples test the construction. All-length bounds,
asymptotics, and the implications in (c) rely on the
[proof](../_proof.md).
