---
name: theory/models_computation/tao_power_rate/L15501_power_sums_under_prefix_restrictions/evidence
desc: |
  Exact checks of the sufficient condition, a grid of
  independent bit laws, and the entropy of the law that
  gives the power sum.
tags: []
sources: []
created: 2026-12-26T08:56:36Z
updated: 2026-12-26T09:01:02Z
---

# theory/models_computation/tao_power_rate/L15501_power_sums_under_prefix_restrictions/evidence

[[theory/models_computation/tao_power_rate/L15501_power_sums_under_prefix_restrictions/_index|..]]

[[theory/models_computation/tao_power_rate/L15501_power_sums_under_prefix_restrictions/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15501_power_sums_under_prefix_restrictions/evidence/main.py
```
or add `--quick`. Both modes use integers and fractions,
take a few seconds or less, and need only the repository
environment and Python standard library.

An integer power comparison bounds $\theta$ above by
$158497/100000$. Check condition (1) at the two stated
upper endpoints. Its left side increases for $p\ge1/2$
and its right side decreases.

For [[theory/models_computation/tao_power_rate/L15501_power_sums_under_prefix_restrictions/_proof|equation (3) in the proof]]
use orders two and three and $p=3/8,1/2,4/7$. Test
all pairs of independent bits with means multiples of
$1/m$, $m=8$ or four in quick mode. Use the smaller
coefficient $q(2p-1)^2$ in place of $a$ on the right.
For bias $i/m$ and reference $p$, raising two to $m$
times the divergence in bits gives
$$
             \left(\frac{i}{mp}\right)^i
             \left(\frac{m-i}{m(1-p)}\right)^{m-i}.
$$
Use $p=1/2$ for deficits and denominator $m^2$ for
the xor. Multiply by $m^2$ and clear the coefficient
denominators before exponentiating. As a negative
control, replacing the factor $1/t$ by one must fail at
$p=4/7$ and $q=2$. Even with coefficient $a$ this fails
for deterministic $X=0$, $B=1$ since $(4/7)^7 3^4>1$.

For $p=4/7$, discrepancy at most one, and nearest count,
enumerate length 14 words, or length nine in quick mode.
Check the number of words, number of occupied classes,
and largest class against $(649,505,3)$ or $(63,49,3)$
respectively. Weight each word by $N_v^{q-1}$. Sum the
weights separately by class and check the class masses.
For weights $w_i$ summing to $Z$ the program uses
$2^{ZH}=Z^Z/\prod_i w_i^{w_i}$ to check the entropy
identity in Section 4 at orders two and three.

The tests cover these finite calculations only. They
give no uniform error estimate, no moment exponent,
and no bound for an individual residue at all depths.
