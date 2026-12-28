---
name: theory/models_computation/tao_power_rate/L16208_uncertainty_of_long_gap_records/evidence
desc: |
  Check ternary gap codes, window weights, integer estimates for
  the classification bound and edited trajectories.
tags: []
sources: []
created: 2026-12-27T11:49:47Z
updated: 2026-12-27T11:55:10Z
---

# theory/models_computation/tao_power_rate/L16208_uncertainty_of_long_gap_records/evidence

[[theory/models_computation/tao_power_rate/L16208_uncertainty_of_long_gap_records/_index|..]]

[[theory/models_computation/tao_power_rate/L16208_uncertainty_of_long_gap_records/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16208_uncertainty_of_long_gap_records/evidence/main.py
~~~

The program uses Python integers and exact fractions, the repository
checker and `evidence/util/gap_records.py` in L16206.
Allow a few seconds. For odd starts through 199, take at most 70 odd
returns, stopping on arrival at one or before a repeated source.
Check that identical gap words of each width $j$ through ten have
equal terminal residues modulo $3^j$ within each record.

For the record from 27, take depths $d=0,\ldots,7$ and lengths
$\ell=1,\ldots,13$. Keep windows ending below $3^{d+\ell}$.
Check distinctness and give each word the product of $2/3^g$ over
the initial $d$ gaps and empirical conditional probabilities over
the following $\ell$ gaps. For $W$ retained words the weights must
sum to at most one and their product times $W^W$ must be at most
one. All 104 tests have a nonempty sample. The option `--quick`
uses starts through 29 and lengths through four, giving 32 tests.

Check the factorial valuation on all 30 remainders, the integral
upper bound on 200 cells of width $1/100$ in $[2,4]$ and a lower
bound on $[3.60,3.61]$. Check the coefficient, slope and entropy
inequalities in the [proof](../_proof.md) by integer comparisons,
including the error threshold of one in 200.

For $Q=-1$ or $Q=2^s w$ with $w\in\{3,9,15,75\}$ and
$0\le s\le8$, put $R=2^{1+v_2(|Q|)}$. Follow 128 edited steps
from $9R-1$. For positive $Q$ also search all $R$ candidate links
from each of $5,7,11,13,17,23$. Check 37 chains, 216 unique link
choices and 2367 edits. On the 3203 prefixes with edit count prime
to three, compare the two output multisets modulo $3^{1+v_3(|Q|)}$
and require them to differ.

Finite records test the formulas and constants. They give no
asymptotic edit density or example of native escape.
