---
name: theory/g0_cycles/L15514_primitive_weight_below_the_critical_field/evidence
desc: |
  Compare primitive prefix counts to surviving rotations.
  Test the diameter and spacing inequalities for windows
  of reversed odd gaps, including windows longer than a lap.
tags: []
sources: []
created: 2026-12-26T11:42:40Z
updated: 2026-12-26T11:42:40Z
---

# theory/g0_cycles/L15514_primitive_weight_below_the_critical_field/evidence

[[theory/g0_cycles/L15514_primitive_weight_below_the_critical_field/_index|..]]

[[theory/g0_cycles/L15514_primitive_weight_below_the_critical_field/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/g0_cycles/L15514_primitive_weight_below_the_critical_field/evidence/main.py
```
or add `--quick`. Both modes take about a second or less.
The arithmetic uses integers and fractions.

Through length 15 the program enumerates primitive negative
words up to rotation. It checks that each has a passing mark.
It compares the number of passing marks at every length and
weight against a prefix recurrence that appends one bit, then
subtracts the counts at shorter primitive roots. The prefix
test on a power is exactly the test on its root, since each
complete passing copy adds positive surplus. The full count
is 2857, and the quick count through length 10 is 137.

For $x=3/2$ the
[[theory/g0_cycles/L15514_primitive_weight_below_the_critical_field/_proof|reversed gap test in (5)]]
applies to 647 of the cycles, or 46 in the quick mode.
For each such cycle check the actual orbit, gap recurrence,
and endpoint cut. For length limit $n$ use
$B=1,2,115,217,2465,26281,3^n$, in both the divisibility
and cutoff tests. Check the complete affine window equation
after clearing denominators and the upper bound on the initial
magnitude. The latter uses $Y_x=3+2\sqrt2$ and a squared
integer comparison. For starts sharing a window check both
the congruence and spacing. In the divisor test at $217$
there are eleven cycles and one pair sharing a window.

Finally sum $2^W$ over the distinct observed windows and check
the bound $e^{\ell S(x)}$ by squaring. At fixed $\ell$ the
integers $2W$ all have the same parity and $e^{2S(x)}=27/4$.
The checks use the indicated finite cycles only. They certify
no asymptotic count, field selection, or pressure bound.
