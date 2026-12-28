---
name: theory/models_computation/tao_power_rate/L16077_record_odd_runs_and_mixed_guards/evidence
desc: |
  Compute the complete list of record starts below 20000.
  Check parallel inverse paths on dyadic rationals and
  positive integers and replay a merger outside the list.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16077_record_odd_runs_and_mixed_guards/evidence

[[theory/models_computation/tao_power_rate/L16077_record_odd_runs_and_mixed_guards/_index|..]]

[[theory/models_computation/tao_power_rate/L16077_record_odd_runs_and_mixed_guards/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16077_record_odd_runs_and_mixed_guards/evidence/main.py
```
or add `--quick`. Both modes use Python integers and
fractions and the repository evidence tools. Allow a few
seconds.

Full mode computes all $b<20000$ in
[[theory/models_computation/tao_power_rate/L16077_record_odd_runs_and_mixed_guards/_index|L16077]]
and checks the exact list $0,1,3,7,15,255$.
Quick mode checks the list only below $256$. The
[proof](../_proof.md) explains the stopping condition.
Each start must close or enter the earlier set in at
most $1000$ steps. This is the only computation needed
for the statement.

For each listed $b$, each $R=0,1,3$, and each
$0\le t\le10$, use $q=3^R$ and
$$
       n=b+q\left(2^t+\bigl((-1-b)q^{-1}\bmod 2^t\bigr)\right)
$$
with least nonnegative residues. Enumerate legal inverse
paths through length ten with at most $t+R$ odd steps.
Compare the guards while the odd allowance remains,
test the reduced dyadic denominator, and compare values
at $n$ and $b$. Quick mode takes both length bounds to
be five. Both modes also recover the inverse word and
meeting from $2075$ and $2217$. These tests sample the
transfer and do not certify it for arbitrary words.
