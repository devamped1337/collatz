---
name: theory/g0_cycles/L15880_repeated_differences_on_separate_odd_paths/evidence
desc: |
  Exact odd paths at five radii, congruences for both pair
  types, digit changes through terminal date 200, and a
  rational enclosure of the exponent.
tags: []
sources: []
created: 2026-12-27T02:31:30Z
updated: 2026-12-27T02:31:30Z
---

# theory/g0_cycles/L15880_repeated_differences_on_separate_odd_paths/evidence

[[theory/g0_cycles/L15880_repeated_differences_on_separate_odd_paths/_index|..]]

[[theory/g0_cycles/L15880_repeated_differences_on_separate_odd_paths/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/g0_cycles/L15880_repeated_differences_on_separate_odd_paths/evidence/main.py
```
or add `--quick`. Both modes use the standard library and
repository evidence helpers, take a few seconds or less,
and use integer and rational arithmetic throughout.

**Four paths.** For $K=5,12,32,100,256$ use $u=4^{-K}$,
$Q=8\cdot2^{\sum_{i=-K}^{K-1}f_i}$, and $M=Q4^K2^{20}$.
The bit length of $3^{|i|}$ gives $\lfloor i\theta\rfloor$,
with the sign adjustment at negative dates. Solve the terminal
congruences backwards and round the first three targets to
the nearest permitted starts. Force the fourth by the signed
sum. Iterate the odd map directly. Check every lift step,
the band, strict lift order, signed sums, the split at zero,
$|Y_{0,j}/(4M)-1|<7u$, and $4(2K+1)$ distinct odd sites.
Quick mode takes the first two radii.

**Two pair types.** Keep the prescribed rows through date
one. Use $(2,4)$ at the single date six and equal marks
elsewhere from date two on. Enumerate all such words allowed
by (2) of the [proof](../_proof.md). For $(n,a_T)$ equal
to $(8,4),(8,2),(13,4),(16,4),(16,2)$ the counts per type
are $27,27,486,2916,1458$. Each complete pair of dates
starting at clock one gives three choices. Each other free
date gives two, except the final clock one before terminal
mark two, which forces two. Quick mode takes the first two
cases.

For each word compute the start classes backwards, then go
forwards through both types. Check integrality, valuations,
terminal residues, and the common starting difference modulo
$Q$ of Section 3. Its two terms are $232/243$ from the fixed
rows and the change from two to four at date six in (4).
This tests the algebra of common records without imposing
the phase intervals or the band in the growing window.

**Digits and exponent.** For $T=4,7,16,33,200$ check every
digit in Section 3 against the change in the cleared terminal
numerator. Check its exact denominator and the modular
recurrence at every available gap from 1 to 11. Quick mode
takes the first three terminal dates. Enclose $\ln x$ for
$x=2,3$ using $t=(x-1)/(x+1)$ and
$$
 0<\ln x-2\sum_{j=0}^{15}\frac{t^{2j+1}}{2j+1}
 \le\frac{2t^{33}}{33(1-t^2)} .
$$
The enclosure of $\theta$ lies below $\sqrt3$, where
$4-x-3/x$ increases for positive $x$. Both endpoints give
values strictly between $0.522248$ and $0.522249$.

The finite checks do not prove equidistribution, bound
collision losses for growing windows, or establish the
asymptotic multiplicity.
