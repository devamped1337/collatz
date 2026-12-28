---
name: theory/models_computation/tao_power_rate/L15855_left_intervals_at_dyadic_cuts/evidence
desc: |
  Compare forward rows with reflected groups before
  and after cancellation. Check all relevant jumps
  at the five centers for finite dates.
tags: []
sources: []
created: 2026-12-27T02:22:18Z
updated: 2026-12-27T02:22:18Z
---

# theory/models_computation/tao_power_rate/L15855_left_intervals_at_dyadic_cuts/evidence

[[theory/models_computation/tao_power_rate/L15855_left_intervals_at_dyadic_cuts/_index|..]]

[[theory/models_computation/tao_power_rate/L15855_left_intervals_at_dyadic_cuts/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15855_left_intervals_at_dyadic_cuts/evidence/main.py
```
or add `--quick`. Both modes take a few seconds or less
and use exact integer arithmetic.

For each center $b/2^h$ and $h<p\le14$ compute the signed
row directly over the complete block at date $p$. Also
compute the reflected groups over $0\le z<b2^{p-h}$
at date $p-h$, then apply the last $h$ steps. Test the
arrival thresholds, signs, and nonarrival deficits of
the [[theory/models_computation/tao_power_rate/L15855_left_intervals_at_dyadic_cuts/_proof|proof]].

For $w=3^p\delta$ an atom at $r$ enters the negated
upper tail precisely when $w>3^p(b-2^hr)$. Keep this
integer threshold for each ordinary and displaced atom,
grouping all negative thresholds into the initial value
at zero. Compare both ways of computing the ordinary
sum and check the two inequalities of (2) after every
jump for $0\le\delta<1/3$. Test the sign of the lower
bound on $12Y\le3^{n/3}$ by cubing the endpoints.
At a tie the sum still takes its preceding value.

Full mode passed 32681 checks on 59 intervals. Quick
mode stops at $p=8$ and passed 870 checks on 29 intervals.
Both modes check the integer power comparison after (4).
The finite rows do not establish the asymptotic rate
or the onset of either eventual interval.
