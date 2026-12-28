---
name: theory/models_computation/tao_power_rate/L15458_counted_agreement_at_two_ages/evidence
desc: |
  Exact lifts and joint count frequencies across positive and
  negative offsets. A map with three cycles tests both signs in
  the translation of the offset set.
tags: []
sources: []
created: 2026-12-26T08:42:41Z
updated: 2026-12-26T08:42:41Z
---

# theory/models_computation/tao_power_rate/L15458_counted_agreement_at_two_ages/evidence

[[theory/models_computation/tao_power_rate/L15458_counted_agreement_at_two_ages/_index|..]]

[[theory/models_computation/tao_power_rate/L15458_counted_agreement_at_two_ages/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15458_counted_agreement_at_two_ages/evidence/main.py
```
or add `--quick`. The full run takes about a second and the
quick run less. Both use integers.

For [[theory/models_computation/tao_power_rate/L15458_counted_agreement_at_two_ages/_proof|the two-age proof]] the program checks every pair
of constant-floor cells on a common refinement for $0\le l\le3$,
$0\le r\le4$ and $-2\le k\le2$. It compares two lifted sites
and counts to direct iteration at quotients $1$ and $4$, then
checks the entire joint count table against the product of
binomials. The quick run stops at $l=1$, $r=2$. At $r=2$,
$k=1$ the real and integer count laws are tested separately.

For a rule with $W(3)=5$, $W(5)=3$, $W(6)=6$ and $W=T$
elsewhere, every start from $1$ through $16$ enters one of
three cycles by date $20$. On every pair the program compares
the offsets at date differences from $-16$ through $16$ with
the period coset. It checks translations after advancing by
$(1,5),(4,0),(2,2)$ dates at differences from $-10$ through
$10$. Both modes run these tests. They do not certify the
asymptotic comparisons, normal limits, or separation estimates.
