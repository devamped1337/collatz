---
name: theory/g0_cycles/L15649_repeated_differences_above_cubic_height/evidence
desc: |
  Rational bounds for the weighted order inequalities and
  modular rank certificates through degree nineteen.
tags: []
sources: []
created: 2026-12-26T23:08:19Z
updated: 2026-12-26T23:08:19Z
---

# theory/g0_cycles/L15649_repeated_differences_above_cubic_height/evidence

[[theory/g0_cycles/L15649_repeated_differences_above_cubic_height/_index|..]]

[[theory/g0_cycles/L15649_repeated_differences_above_cubic_height/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/g0_cycles/L15649_repeated_differences_above_cubic_height/evidence/main.py
```
or add `--quick`. Both modes use integer and rational
arithmetic and take a few seconds or less. The full run
passes eight checks, one per row in Section 4 of the
[proof](../_proof.md). The quick run passes three checks
covering the first three rows.

The program rounds each square root down to a multiple
of $10^{-13}$ by integer square root. This decreases the
lower bounds on $s(0),s_*,\lambda$ and increases the
upper error $e_l$. In every row it checks $s(0)>1$,
$a<s_*$, $5a/2<2s_*-1$, $\lambda>.333$ and
$s(0)-1+.1\lambda-e_3>.00021854$. Starting at degree three
it tests the Taylor matrix while $e_l\ge s(0)-1$ using
the same directed bounds. It takes the strict row cutoff
with a downward-rounded $s(.1)$, hence a subset of
the admissible rows.

The integer entries use $0^0=1$. A pivot must be invertible
modulo 65521. Full rank certifies a nonzero integer minor.
A printed last degree of two means the inequalities alone
suffice. The full run reaches degree nineteen and 210
columns. These are the finite inputs of Section 4. The
analytic estimates, lattice projection and limits in
Sections 1–3 require the written argument.
