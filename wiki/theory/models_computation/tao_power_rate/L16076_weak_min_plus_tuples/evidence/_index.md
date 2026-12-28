---
name: theory/models_computation/tao_power_rate/L16076_weak_min_plus_tuples/evidence
desc: |
  Replay both normal-digit path constructions on a
  two-start block, check the prescribed digit periods,
  and test a lexicographic tuple whose second coordinate
  is unbounded on the exceptional set.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16076_weak_min_plus_tuples/evidence

[[theory/models_computation/tao_power_rate/L16076_weak_min_plus_tuples/_index|..]]

[[theory/models_computation/tao_power_rate/L16076_weak_min_plus_tuples/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16076_weak_min_plus_tuples/evidence/main.py
```
or add `--quick`. Both modes use Python integers and
the repository evidence tools. Allow a few seconds.

For §2 of the
[[theory/models_computation/tao_power_rate/L16076_weak_min_plus_tuples/_proof|proof of L16076]]
start with $8v+4,8v+5$, which reach $3v+2$ in three
steps with respective words $001,100$. Set
$v=2^d(2w+1)-1$ so the next $d$ steps are odd and the
following step is even. This gives
$t=d+4$, $h=d+1$, $r=2^{d+3}-4$, $c=(3^h-1)/2$ in
the agreement formula with variable $w$. For $d=1,2$,
$b=2,3,6$, $k=6^{2d}$ and both choices $s=0,k$,
form the progressions in (2). Use $m=12k,z=1$ and
the first allowed $W$ giving $x_1$ prime to three
and odd $y$. Check the offsets, both binary blocks
(the first is empty for $s=0$), the low trits,
sample size, growth or contraction, and every actual
parity and endpoint, including by separate odd-map
iteration. Quick mode uses $d=1$.

For $3\le d\le7$ replay the remainder recurrence over
one proposed period with $(p,J,r_0)=(2,3^d,2)$ and
$(3,2^d,1)$. Check return and equality with the
claimed sets of residues. Quick mode stops at $d=4$.

For each $n\in U$ with $2\le n\le4096$ (quick mode
$128$), test weak decrease and membership in the
exceptional set for the following binary tuple. On
powers of two take $(0,\ell_2(n))$ and elsewhere
$(1,0)$. Both pieces are regular, so a path restricted
to the appropriate piece can count digits or pay a
constant. The first coordinate may use a constant
one fallback and a zero path on powers of two.
Indeed a power of two above one halves to a shorter
power, while all other values already attain the
maximum. This illustrates why the scalar finite-range
assertion need not apply to later coordinates.

The checks do not prove normality, the manuscript
inputs, or any general exclusion.
