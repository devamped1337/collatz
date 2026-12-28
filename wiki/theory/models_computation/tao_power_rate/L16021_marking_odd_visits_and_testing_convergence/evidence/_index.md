---
name: theory/models_computation/tao_power_rate/L16021_marking_odd_visits_and_testing_convergence/evidence
desc: |
  Count the changed cycle and its heads. Compare mark polynomials
  with all subsets of dates and stamps with shifted first visits.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16021_marking_odd_visits_and_testing_convergence/evidence

[[theory/models_computation/tao_power_rate/L16021_marking_odd_visits_and_testing_convergence/_index|..]]

[[theory/models_computation/tao_power_rate/L16021_marking_odd_visits_and_testing_convergence/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16021_marking_odd_visits_and_testing_convergence/evidence/main.py
```
or add `--quick`. Both modes use integer arithmetic and
take a few seconds or less.

Reconstruct the original path from $1201$ to one and the
altered cycle from their shortcut rules. Check their lengths
and odd counts, the altered minimum, and the lists of heads
on the cycle under both rules at tilt $1/16$. Compare
$2^{at}y$ exactly by raising to the denominator of $a$.

For both rules enumerate all mark subsets of nine visits
from the first 64 odd starts and $1201$, with the reciprocal
table and the head table at $1/16$. Compare their date masses
to polynomial multiplication and check the variation identity
of the proof, Section 1. Quick mode uses seven visits and the
first eight odd starts plus $1201$. Both modes also check the
two-schedule counterexample.

Test (14) before summing over starts, by counting stamps at
dates $7,8,15,24,50,100$. Use all integer ranks from the
first $8r>n+1$ through $\lfloor(n+1)/2\rfloor+1$, both
maps, and both endpoint tilts $1/16,53/256$. Full mode uses
the first 1024 odd starts. Quick mode uses the first 64 and
$1201$. Require a visit to one or to the altered cycle by
the end of each sampled path. These finite data do not
bound the infinite delay tail or establish any coefficient
limit.
