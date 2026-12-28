---
name: theory/models_computation/tao_power_rate/L15454_recovering_an_orbit_from_two_dilations/evidence
desc: |
  Check the signed and absolute conditional means on whole binary
  periods, both exact products of order two, the dyadic choices,
  and examples separating the three kinds of equality.
tags: []
sources: []
created: 2026-12-26T08:21:23Z
updated: 2026-12-26T08:21:23Z
---

# theory/models_computation/tao_power_rate/L15454_recovering_an_orbit_from_two_dilations/evidence

[[theory/models_computation/tao_power_rate/L15454_recovering_an_orbit_from_two_dilations/_index|..]]

[[theory/models_computation/tao_power_rate/L15454_recovering_an_orbit_from_two_dilations/evidence/main.py|main.py]]: ...

***

Run from the repository root with

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15454_recovering_an_orbit_from_two_dilations/evidence/main.py
```

Add `--quick` for the smaller grid. Both modes take a few
seconds or less. The program uses integer arithmetic in the
repository environment.

The default grid uses $t=0,\ldots,8$ and
$a=1,\ldots,32$ together with $85,97,255,256,257$.
Quick mode ends at $t=6$ and replaces $1,\ldots,32$ by
$1,\ldots,8$. At each depth the program counts the odd
residues from two disjoint intervals of $3\cdot2^{t+1}$
consecutive integers after excluding multiples of two or
three. It then runs all $U\bmod 2^{t+1}$ and all odd slopes
modulo that modulus. It compares slope sums with direct
orbits at $a,1$ for signed means and with enumeration in
a single valuation class for absolute means.

The sum over two independent slopes at each common $U$
is the square of the one-slope sum. Write $q=2^t$ and
$L$ for the integer formed by the first $t$ disagreement
bits, earliest first. The unnormalized sums over $U$ of
these squares in
[[theory/models_computation/tao_power_rate/L15454_recovering_an_orbit_from_two_dilations/_proof|the two identities (17) and (18)]]
must be $4q^2 L$ and $2q^2 e_t^2$ respectively.

Both modes check the two endpoint values and both forms
of the dyadic ambiguity on positive starts through $128$,
requiring entry into $1,2$ within $256$ iterations in this
sample. With adjacent offsets $1,2$ and slopes $1,5$,
input $10$ exhibits a cross-group tie with both internal
orders strict. Input $34$ gives a tie inside the first
pair followed by reversal, and input $1$ gives a merger
there. The program also checks the four lifts of
[[theory/models_computation/tao_power_rate/L15454_recovering_an_orbit_from_two_dilations/slopes|the example with slopes distinct modulo four]]
for $0\le v<16$.

This finite evidence does not test the convergence, Gaussian
comparison, integer mark transfer, high moments, or analytic
continuation. No case involving a start missing one is tested.
