---
name: theory/models_computation/tao_power_rate/L15464_predicting_the_fair_inverse_bits/evidence
desc: |
  Compare endpoint rectangles with adjusted states for
  every word up to ten bits, four seeds, and all prefix
  lengths. Check the entire posterior partition.
tags: []
sources: []
created: 2026-12-26T08:28:47Z
updated: 2026-12-26T08:28:47Z
---

# theory/models_computation/tao_power_rate/L15464_predicting_the_fair_inverse_bits/evidence

[[theory/models_computation/tao_power_rate/L15464_predicting_the_fair_inverse_bits/_index|..]]

[[theory/models_computation/tao_power_rate/L15464_predicting_the_fair_inverse_bits/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15464_predicting_the_fair_inverse_bits/evidence/main.py
```

The default run takes about a second. With `--quick` it takes
less than a second. Both modes use exact integer arithmetic.

The full run covers lengths $N=1$ through $10$ and the quick
run stops at $8$. The seeds in the real and ternary coordinates
are $(0,0),(1/3,4),(13/17,-1),(22/23,47)$. For every seed and
every one of the $2^N$ true words the program finds all image
rectangles containing its endpoint. Independently it follows
the adjusted states for labels $-N$ through $N$, with their
denominators cleared. This tests the partner rule in the
[[theory/models_computation/tao_power_rate/L15464_predicting_the_fair_inverse_bits/_proof|proof]].

For every $0\le k\le N$ the program compares the partition
by the final $k$ letters with the partition by state at time
$N-k$. Both modes include a split into classes of sizes one
and two. The tests concern exact finite endpoints. They do
not test the stationary comparison, the entropy estimates,
or the limiting Brownian law.
