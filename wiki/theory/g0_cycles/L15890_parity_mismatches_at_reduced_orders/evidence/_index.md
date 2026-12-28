---
name: theory/g0_cycles/L15890_parity_mismatches_at_reduced_orders/evidence
desc: |
  Rational rate bounds, the 33 phase cells for order two,
  and unwrapping tests on clocks with repeated phases.
tags: []
sources: []
created: 2026-12-27T02:33:04Z
updated: 2026-12-27T02:33:04Z
---

# theory/g0_cycles/L15890_parity_mismatches_at_reduced_orders/evidence

[[theory/g0_cycles/L15890_parity_mismatches_at_reduced_orders/_index|..]]

[[theory/g0_cycles/L15890_parity_mismatches_at_reduced_orders/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/g0_cycles/L15890_parity_mismatches_at_reduced_orders/evidence/main.py
```
or add `--quick`. Both modes use integers and rational
arithmetic and take a few seconds or less. The full run
passes 41 checks and the quick run passes 31.

Both modes check the strict rate comparisons in Sections
4–8 of the [proof](../_proof.md). For binary logs extract
a power of two to reduce the argument to $1\le y\le2$.
Sum $z^i/i$ over odd $i$ through 47 at $z=(y-1)/(y+1)$
for a lower bound on $\frac12\ln y$. Add
$z^{49}/(49(1-z^2))$ for an upper bound. Bound the entropy
terms from below and the alphabet logs in the denominators
from above.

Both modes do the complete order-two enumeration.
For $v=2^u$ the phase cuts are $1,2,3/2$ and
$2^{1+\lfloor j\log_2 3\rfloor}/3^j$ for $1\le j\le31$.
The open intervals suffice by the boundary estimate of
Section 3. At each midpoint, advance $v$ by factors
$3/2$ below $4/3$ and $3/4$ above, suppressing exponent
zero at $v>3/2$. The program checks the maximum total
over all cells and compares its 125th power with $2^{4196}$.

For (3) the full run uses synthetic triples $(a_0,k,g)$
equal to $(84,53,2),(65,41,4),(19,12,3)$. The quick run
uses the first. Starting from $E_i=\lfloor i a_0/k\rfloor$,
add one when the clock is two and $\lfloor i/k\rfloor$
is one modulo $g$. This varies the marks across repeated
phases. Check positivity of all gaps. For every date
$i$ and $z=\pm1,\pm2$, use $r_*=k+1$ and the lag matching
$i-z$ to $i+r_*$. Compare the directly unwrapped target
mark with the second formula of (3).

These checks test finite steps. They give no examples of
long cycles and do not establish the entropy or asymptotic
arguments.
