---
name: theory/models_computation/tao_power_rate/L15887_odd_excess_in_every_ternary_class/evidence
desc: |
  Compare signed counts from the odd clock and from
  inverse paths at height crossings. Use every class
  through three trits and include exact boundary ties.
tags: []
sources: []
created: 2026-12-27T03:55:43Z
updated: 2026-12-27T03:55:43Z
---

# theory/models_computation/tao_power_rate/L15887_odd_excess_in_every_ternary_class/evidence

[[theory/models_computation/tao_power_rate/L15887_odd_excess_in_every_ternary_class/_index|..]]

[[theory/models_computation/tao_power_rate/L15887_odd_excess_in_every_ternary_class/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15887_odd_excess_in_every_ternary_class/evidence/main.py
```
or add `--quick`. Both modes take about a second or less
and use Python integers and fractions with the repository
evidence tools.

In the notation of [[theory/models_computation/tao_power_rate/L15887_odd_excess_in_every_ternary_class/_index|L15887]],
take $1\le n\le12$, every $0\le m\le n$, and every
$0\le h\le3$. Quick mode takes $n\le8$ and $h\le2$.
Both use
$$
                \rho\in\{1,9/8,4/3,3/2,7/4,31/16\}.
$$
At each choice compare the entire signed row indexed
by the residue modulo $3^h$. One side iterates $U$
from every start through $\rho2^n/3^m$. This suffices
since $U(x)\ge3x/2$. The other side starts from the
alternating sums on the classes and removes the
crossings in [[theory/models_computation/tao_power_rate/L15887_odd_excess_in_every_ternary_class/_proof|§2 of the proof]].
Enumerate the full inverse words to subtract the total
and shorter words to restore twice the even count, with
the starting class doubled. At date zero the site is
odd and no restoration is needed.

This checks 2,160 full rows or 792 quick rows.
Both modes also check that the three half-open intervals
from site one cover $[1,2)$. The program gives no
estimate for the infinite tree, the signed history
hypothesis, or the asymptotic error.
