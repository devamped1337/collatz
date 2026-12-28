---
name: theory/g0_cycles/L16053_regular_lags_at_a_minimum
desc: |
  At a minimum m of a positive odd cycle, only O(m^0.31968)
  lags have halving totals differing by at most one. A local
  version forces pairs near powers of two in long finite paths.
  There is no upper bound assumed on the odd sites.
tags: []
sources: []
id: L16053
statement: |
  Use positive odd integers with 2^e_i x_(i+1)=3x_i+1, e_i>=1,
  E_0=0, E_(i+1)-E_i=e_i. Put m=x_0, L=ceil(log_2(16m)),
  rho=.31968. On a path on [-T,T+L], T>=1 integral, suppose
  x_i>=m for |i|<=T and x_0,...,x_T distinct. There are
  O(m^rho) lags 0<=r<=T for which E_(i+r)-E_i has range at
  most one over -T<=i<L. On a least odd cycle of period K>=2
  with minimum m this bounds the number of regular residues,
  those lags mod K with range at most one around the whole
  cycle. Any set of residues with all pairwise differences
  regular has size <=L+1.
  On the finite path suppose also T<=m and x_i>=m throughout.
  For 0<w<1, q a positive integer, B=mw+T, if Tw/q>C B^rho
  for an absolute C sufficiently large, then >> Tw/(q B^rho)
  distinct positive multiples h of q up to T have some
  x_i,x_(i+h) on the path and some integer |a|>=2 with
  |log_2(x_(i+h)/x_i)-a|<=w+T/(3m ln 2). All constants
  are absolute. [map: odd Syracuse]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g0_cycles/L16053_regular_lags_at_a_minimum

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L16053_regular_lags_at_a_minimum/_proof|_proof]]: Use a visit to the minimum to rule out equal lift sums.
Encode the lifts in monotone blocks and count their ordered
differences by intersecting Hamming spheres. Apply the
resulting estimate on each short interval of phases.

[[theory/g0_cycles/L16053_regular_lags_at_a_minimum/evidence/_index|evidence/]]: Test each rate by rational bounds, check pair sums for
local families under two choices of alignment, and
reconstruct a difference from its forward marks.

***

**At any odd spread, only $O(m^{.31968})$ lags of a
cycle with odd minimum $m$ can have halving totals
confined to two consecutive integers.**

## Statement

Take positive odd sites with $2^{e_i}x_{i+1}=3x_i+1$,
$e_i\ge1$. Write $E_0=0$, $E_{i+1}=E_i+e_i$, $m=x_0$,
$L=\lceil\log_2(16m)\rceil$, and $\rho=.31968$.

On a path indexed by $[-T,T+L]$, $T\ge1$ integral,
suppose $x_i\ge m$ for $|i|\le T$ and $x_0,\ldots,x_T$
are distinct. At most $O(m^\rho)$ lags $0\le r\le T$
have $E_{i+r}-E_i$ of range at most one over $-T\le i<L$.

For a cycle of least odd period $K\ge2$ centered at the
minimum, call a residue $r\bmod K$ regular if the range is
at most one around the whole cycle. The same bound holds
for the count of regular residues. A set of residues whose
pairwise differences are all regular has size at most $L+1$.

On the finite path suppose also $T\le m$ and $x_i\ge m$
throughout. Let $0<w<1$, $q$ be a positive integer, and
$B=mw+T$. If $Tw/q>C B^\rho$ for a sufficiently large
absolute $C$, then $\gg Tw/(qB^\rho)$ distinct multiples
$1\le h\le T$ of $q$ have a pair $x_i,x_{i+h}$ on this path
and an integer $|a|\ge2$ satisfying
$$
 \left|\log_2(x_{i+h}/x_i)-a\right|\le w+T/(3m\ln2).
$$
The implied constants are absolute.

## What it says

For example, take $T=\lfloor m^{.40}\rfloor$, $w=m^{-.04}$,
and $q=1$. The hypotheses on such paths force
$\gg m^{.0531072}$ different lags with larger to smaller
ratio at least $4-O(m^{-.04})$, since
$.36-.96\rho=.0531072$.

## What it does not give

There is no lower bound here on the number of regular
lags in an integer cycle. The pairs can occur far above
the minimum, and the exponent $a$ can vary with the pair.

## What was on file and what is new

L15564 uses the order of dyadic lifts around cycles near
spread four. L15880 treats differences on separate paths.
L15893 counts time differences near a cycle maximum under
height, spread, and analytic assumptions. Here one visit
to the minimum for each offset suffices for distinct
pair sums. The count allows arbitrary positive halving
exponents and does not order a full lap of lifts.

**The search behind "new".** The comparison used the
ledger, theory and research indexes, research text, and
library cards for regular lags, duration totals, repeated
differences, and the exponent $.31968$. No external
priority search was made.

## Standing

Author-recorded at tier 0. The GPT-6 card author read the
working argument on simultaneous shifts and derived the
minimum comparison, the variable-alphabet bound, and both
applications. The finite checks are author checks.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** The proof uses no other claim.
The three cycle results above are comparisons only.

## How to verify

Check the case of the largest label at offset zero in
the [proof](_proof.md), then the bound on the final clock
and the off-diagonal sampling weights. The
[finite checks](evidence/_index.md) cover the numerical
rates and local lift calculations.

## Roadmap

The count leaves the cycles with few regular lags
untested for exclusion.
