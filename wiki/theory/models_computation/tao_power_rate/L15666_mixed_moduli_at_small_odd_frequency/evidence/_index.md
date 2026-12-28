---
name: theory/models_computation/tao_power_rate/L15666_mixed_moduli_at_small_odd_frequency/evidence
desc: |
  Compare the crossing and class identities with direct
  iteration. Test both endpoints, all short initial words,
  unit periods and exact cancellations at mixed orders.
  The checks concern finite identities only.
tags: []
sources: []
created: 2026-12-26T23:17:12Z
updated: 2026-12-26T23:17:12Z
---

# theory/models_computation/tao_power_rate/L15666_mixed_moduli_at_small_odd_frequency/evidence

[[theory/models_computation/tao_power_rate/L15666_mixed_moduli_at_small_odd_frequency/_index|..]]

[[theory/models_computation/tao_power_rate/L15666_mixed_moduli_at_small_odd_frequency/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15666_mixed_moduli_at_small_odd_frequency/evidence/main.py
```
or add `--quick`. Both modes use integer arithmetic and
the shared tools package. Allow a few seconds. The checks
concern steps of the
[[theory/models_computation/tao_power_rate/L15666_mixed_moduli_at_small_odd_frequency/_proof|proof of L15666]].
They do not test the asymptotic estimates.

## Crossings

For $1\le m\le5$ and $1\le b\le7$ take every integer
$y\in[2^b,2^{b+1})$, using both $Y=y$ and $Y=y+1/3$.
Compare all starts removed by direct iteration of $U$
with the multiset from the crossing rule (6), enumerating
predecessors one shortcut at a time. Include the case
of zero previous odd departures, when the crossing site
may be divisible by three. For every class modulo
$1,3,5,15,35,45$, compare the direct retained sign with
the initial imbalance plus twice the loss in the rotated
class at $Y/2$ minus the current loss. Quick mode takes
$m\le3$, $b\le4$ and moduli $1,5,15$.

Independently check the three choices in Section 8 at
all mantissas in $[1,2)$ on a grid of denominator $1024$
or $64$ in quick mode. At $\rho=1$ test the depth one
and two rules against the exact remainders for
$1\le r\le36$ in both modes.

## Initial words

At $u=1,5,7,11,13$ and durations $1\le N\le11$ reverse
both possible shortcut steps and replay each resulting
initial word. Use all lengths from zero to $\min(3,N)$
and the full length $N$. For each modulus
$1,5,9,15,25,35,63$ compare the joint counts by word,
total odd count and input residue with the shorter rows
at $u$ and the congruence (15) for every possible initial
word. Quick mode takes $u=1,5$, $N\le6$, and moduli
$1,5,15$.

## Periods and lifts

For each $1\le a\le4$ test the unit output distribution
in Section 3 over a full period at every unit input
modulo $3^{a+1}$, then over all those inputs at each
fixed gap in the period. Quick mode stops at $a=3$.

For lengths $L_0=1,2$ and $q=1,5,7,15,35$, and length
three with $q=1,7$, put $P=\operatorname{ord}_{3^{L_0}q}(2)$.
Enumerate the increasing lists of dates at all three
durations $L_0P-1,L_0P,L_0P+1$. For every vector of
residues modulo $P$, including those absent, check the
two binomial bounds before (16). Quick mode takes lengths
one and two with $q=1,7$.

For $d=5,7,13,19,25,35,91$ and
$2+v_3(\operatorname{ord}_d(2))\le b\le5$ test that the
shift $H$ in Section 5 has $3H$ as the full period and
that each triple from $0\le s<H$ consists of three
distinct residues modulo $3^b d$ agreeing modulo
$3^{b-1}d$. Thus the corresponding primitive character
sum on that triple vanishes exactly. At the first tested
depth check that the shift fixes the lower residue
already. Quick mode takes $d=5,7,19$ and $b\le4$.

| Scope | Full | Quick |
| --- | ---: | ---: |
| Cutoffs | 2540 | 180 |
| Class signs | 264160 | 3780 |
| Odd floors at the excluded upper endpoint | 1307 | 77 |
| Odd floors at the included lower endpoint | 571 | 37 |
| Removed starts at sites divisible by three, with multiplicity | 726 | 28 |
| Joint initial word distributions | 1715 | 144 |
| Nonempty cells in these distributions | 19586 | 565 |
| Unit input periods | 240 | 78 |
| Exponent list grids | 36 | 12 |
| Residue vectors over these grids | 40068 | 240 |
| Mixed character triples | 1578 | 94 |
