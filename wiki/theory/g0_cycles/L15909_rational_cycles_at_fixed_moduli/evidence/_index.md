---
name: theory/g0_cycles/L15909_rational_cycles_at_fixed_moduli/evidence
desc: |
  Check every return in selected rational cycles, their
  modular representatives and their cleared differences.
tags: []
sources: []
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15909_rational_cycles_at_fixed_moduli/evidence

[[theory/g0_cycles/L15909_rational_cycles_at_fixed_moduli/_index|..]]

[[theory/g0_cycles/L15909_rational_cycles_at_fixed_moduli/evidence/main.py|main.py]]: ...

***

Run from the repository root. Allow a few seconds.
The [proof](../_proof.md) supplies the infinite families
without relying on these examples.

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L15909_rational_cycles_at_fixed_moduli/evidence/main.py
uv run --no-sync python wiki/theory/g0_cycles/L15909_rational_cycles_at_fixed_moduli/evidence/main.py --quick
~~~

## Examples

For $Q=1,6,12$ use $(k,S)=(853,1352)$ from $485/306$
in part (a). For $Q=6$ also take three copies before
editing once. For part (b) use the two columns
$(53,84),(41,65)$ with coefficients three and eight.
Check both the floor list and the edited list on
$(487,772)$. Full mode adds $(2901,4598)$ from
$1054/665$ for $Q=30,60$, and the five-copy case
$(4265,6760)$ for $Q=6$. These last totals check (3)
when the copy count itself is divisible by five.

The program starts from the totals. It checks the
classes and drift directly, independently of their
continued fraction origin. For the bounds on $\ln2$
and $\ln3$ use twice the series for
$\operatorname{atanh}(1/z)$ at $z=3,2$. Round down
each of 80 terms to units of $2^{-80}$. The omitted
tail is below $4z^{-161}<2^{-80}$, so adding 81 units
suffices for the upper endpoints.

## Arithmetic

Form the initial numerator by affine composition. Compare
it with the unedited value and check the geometric
divisor for repeated totals. After reduction, compute
every next cleared site by integer division. Check the
exact valuation, primitive closure, heights and local
returns after division. At $Q=6$ the initial residue
for the length 853 list is 19 modulo 48 and three
modulo 16. Choosing the smallest positive representatives
modulo six instead loses an exact valuation on this list.

Find an actual repeated block among the unedited
positions from index four through the end. Check the
divisibility of the difference of the two cleared
starting sites with the extra factor of two. Every
example has odd $k$, so this search includes
$k-t-3=t+2$ possible starts.
