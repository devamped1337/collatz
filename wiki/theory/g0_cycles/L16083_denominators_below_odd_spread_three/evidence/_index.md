---
name: theory/g0_cycles/L16083_denominators_below_odd_spread_three/evidence
desc: |
  Enclose both signed inequalities at the endpoints of
  every parameter row. Test zero propagation in rotation
  runs and signed support counts on a small binary cube.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g0_cycles/L16083_denominators_below_odd_spread_three/evidence

[[theory/g0_cycles/L16083_denominators_below_odd_spread_three/_index|..]]

[[theory/g0_cycles/L16083_denominators_below_odd_spread_three/evidence/main.py|main.py]]: ...

***

From the repository root run
```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L16083_denominators_below_odd_spread_three/evidence/main.py
```
or add `--quick`. Both modes use Python integers,
`Fraction`, and the repository harness. Allow a few
seconds.

Both modes certify the numerical comparisons in Sections
1, 2, and 7 of the [proof](../_proof.md). Use the twelve
odd terms and geometric remainder in Section 7.
Check the three initial exponents, the lower bound on
the rank exponent, and the logarithmic error exponent.
Cover the range from $0.215$ to one by the seven
adjacent intervals. At both endpoints of each row check
the two strict margins including the $\beta$ terms,
and check the strict condition on $\tau,\delta$.

For Section 4 take each reduced step $p'=v/Q$ with
$1/2<p'<2/3$ and $Q\le31$ (through $13$ in quick mode).
For each integral cutoff strictly between $Q-v$ and $v$
classify the active residues by their predecessors.
Collect the runs through the first inactive step.
From zero iterate (6) for each run with all active
signed marks from $-4$ through $4$ and
$\sigma b\in\{-5,-1,1,5\}$. Check the propagated zero,
the divisibility of the first mark, and the consequence
of a zero first mark whenever the recurrence is integral.

For Section 6 enumerate every ordered quadruple on
the cube of dimension four (three in quick mode).
Count differences with no entry of magnitude two by
their support size and compare with the product in
(10). Check Fourier positivity for a small example
with $\delta=2/5$ and $P$ equal to one plus the sum
of singleton characters. This tests the signs in
the construction. The sine coefficients in the proof
apply in large dimension.

The checks do not verify L14700(a), the asymptotic
moment estimate, or a period threshold. No cycle in
the eventual range is tested.
