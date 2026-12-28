---
name: theory/models_computation/tao_power_rate/L15769_rapid_arrivals_with_sparse_changes/evidence
desc: |
  Verify both block counts by doubling and by the full
  gap sum. Test short paths against an independent affine
  formula and the actual forward odd returns.
tags: []
sources: []
created: 2026-12-27T07:43:02Z
updated: 2026-12-27T07:43:02Z
---

# theory/models_computation/tao_power_rate/L15769_rapid_arrivals_with_sparse_changes/evidence

[[theory/models_computation/tao_power_rate/L15769_rapid_arrivals_with_sparse_changes/_index|..]]

[[theory/models_computation/tao_power_rate/L15769_rapid_arrivals_with_sparse_changes/evidence/main.py|main.py]]: ...

***

Run from the repository root using Python and the shared
tools. The computation uses only integer arithmetic and
takes a few seconds in either mode.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15769_rapid_arrivals_with_sparse_changes/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15769_rapid_arrivals_with_sparse_changes/evidence/main.py --quick
~~~

## The two block bounds

Use the parameters in the
[[theory/models_computation/tao_power_rate/L15769_rapid_arrivals_with_sparse_changes/_proof|proof, Section 2]].
In (2) separate $g=1$. The rest of the sum is
$C_i(2u\bmod p,b-1)$, since dropping one doubling
preserves the digit to be divided out. Thus at each
positive depth fill the table in increasing budget
from zeros at budget zero. Compare every entry with
the full sum over gaps using the previous depth.
The second calculation takes the least count over
all lifts before summing.

Both modes check all 196,992 entries at positive depths
for $a=3$ and 228,800 for $a=5$. They require the
two stated minima, the quotas $2^e$ and the strict
inequalities $2^B<a^h2^l$. This is the full finite
computation used in the proof.

## Short paths

For each unit class $u\bmod a^d$ and $c=-1,1,7$
take an odd representative $y\equiv cu\bmod a^d$
in $[200a^d,202a^d)$. Follow each sequence of inverse
gaps of length $d-1$ by applying $x\mapsto(2^g x-1)/a$
to $u$ and keeping integral units. At this length the
original $d$ digits determine every unit test.

Separately, for forward gaps of the same length $k=d-1$
with partial sums $H_i$, $H_0=0$, test
$$
 n=\frac{2^{H_k}y-c\sum_{i=0}^{k-1}a^{k-1-i}2^{H_i}}{a^k}
$$
for integrality and the unit condition. Require positive
distinct starts, exact forward gaps and the prescribed
target. Compare path counts at each total through 16,
or through eight in quick mode. The totals are 3,360
and 1,440 paths for three and five respectively, or
336 each in quick mode.

These tests do not check asymptotic pruning, arbitrary
changed images, or the existence of separated targets
for the ordinary map.
