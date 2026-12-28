---
name: theory/models_computation/tao_power_rate/L15442_ternary_poisson_equation/evidence
desc: |
  Compare iterated transfer on the cylinder basis with
  positive integer orbits. Test a signed source and both
  changes of cutoff using exact rational sums.
tags: []
sources: []
created: 2026-12-26T08:36:06Z
updated: 2026-12-26T08:36:06Z
---

# theory/models_computation/tao_power_rate/L15442_ternary_poisson_equation/evidence

[[theory/models_computation/tao_power_rate/L15442_ternary_poisson_equation/_index|..]]

[[theory/models_computation/tao_power_rate/L15442_ternary_poisson_equation/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15442_ternary_poisson_equation/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15442_ternary_poisson_equation/evidence/main.py --quick
```
Both modes take about a second or less. The program uses
the repository tools, integers, and exact fractions.

For each class indicator $\phi$ at depths one and two,
compute $2^n K^n\phi$ and compare its entire table with
the counts by endpoint among positive starts over the joint
period $2^n3^{n+s}$ at starting depth $s$. Use times one
through five, or through three with `--quick`.

For moduli $3^r$ with $0\le r\le4$ (through two in quick
mode), form (4) of the
[[theory/models_computation/tao_power_rate/L15442_ternary_poisson_equation/_index|statement]]
with a signed mean-zero $g$ modulo nine and
$w(x)=(-1)^x/x$ through $37$, zero afterwards. Compute $h$
by $g-Pg$ and $\sigma$ by the integer recurrence. Compare
the equation on every class with the sum of these two sources.

Independently take $w(x)=1/x$ and truncate at $R=24q$.
The left side on each class must equal the odd source through
$Tx\le R$ plus the gain on odd $2R/3<x\le R$ less the loss
on even $R<x\le2R$. Check the signed change against
$-\ln(4/3)/(2q)$ with error $1/R$ and alternating rational
bounds on the logarithm. Each interval contains whole blocks
of length $2q$. On each block the chosen term differs from
the average integral by at most the drop in $1/x$. The
drops telescope on the two intervals to $1/R$ in total.

Finally the program checks the two geometric ratios in
[[theory/models_computation/tao_power_rate/L15442_ternary_poisson_equation/_proof|Section 2 of the proof]] by integer powers.
These calculations do not establish a limiting law, the
classification, or existence of an escape.
