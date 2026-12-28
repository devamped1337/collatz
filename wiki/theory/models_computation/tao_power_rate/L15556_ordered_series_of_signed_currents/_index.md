---
name: theory/models_computation/tao_power_rate/L15556_ordered_series_of_signed_currents
desc: |
  One signed current between any two starts has ordinary
  convergence on every residue class and cancellation at a
  cutoff against varying tables and polynomial phases.
  Its boundary mass is diffuse. Deleting the arrow out of five
  leaves a unit error on a component indicator. A separate
  sparse example works for both signs.
tags: []
sources:
  - "J.-H. Evertse and R. G. Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), equation (1.1)."
id: L15556
statement: |
  Use T(2n)=n, T(2n+1)=3n+2 on positive integers. For any fixed
  positive integers m,v there exists a real current j with
  partial j(y)=j(y)-sum_(Tx=y) j(x)=b(y) for b=delta_m-delta_v.
  Write R_Y=partial(j 1_(x<=Y))-b. For every periodic f the
  series sum_x j(x) f(x) converges in order of increasing x and
  sum_x j(x)(f(x)-f(Tx))=f(m)-f(v). For large Y, R_Y is supported
  in [Y/3,3Y] with bounded first norm. For some absolute p>1,
  sum_(Y<x<=2Y) |Y j(x)|^p + sum_x |Y R_Y(x)|^p = O_(m,v)(Y).
  For B_Y=j or R_Y and any fixed continuous W compactly supported
  in (0,infinity), optionally times a fixed interval indicator,
  sum_x B_Y(x) W(x/Y) F(x) tends uniformly to zero for the
  following tests. Use arbitrary complex tables of modulus at
  most one of any period Q<=Y^eta for some eta>0, or exp(2 pi i
  P(x)) for real polynomials of any fixed bounded degree.
  Assuming the finite-place rational Subspace Theorem through
  L14137, also use exp(2 pi i alpha x) times such a table of
  period Q=o(Y) with arbitrary real alpha. For every A>0 some
  eta_A>0 gives O_(A,W,m,v,chi)((ln Y)^(-A)) on smooth W
  against tables with Q<=Y^eta_A for j and for the residual
  with 1_(x<=Y) replaced by any fixed smooth cutoff chi(x/Y)
  equal to one below one and zero above two.
  For (m,v)=(5,1) one can require j(5)=0. Then R_Y pairs to
  -1 with the indicator of visiting five for every Y, and the
  table conclusion fails for Q=ceil(4Y) on that band.
  Separately for either odd rule (3x+epsilon)/2, epsilon=+1
  or -1, there is such a current with the stated divergence,
  ordinary convergence and identity, and residual support,
  limsup ||R_Y||_1<=2, and residual cancellation against
  continuous W times tables of each fixed period. Its support
  through Y has size at most exp(O(sqrt(ln Y) ln ln Y)).
  It lies in every ell^r, r>1, as does the diffuse current.
  The plus deletion example applies to this current too.
  For the minus sign five and one are on separate cycles.
  [map: shortcut T and the negative offset comparison]
status: proved
tier: 0
depends_on: [L13806, L13897, L14137, L14164]
created: 2026-12-26T11:48:49Z
updated: 2026-12-26T11:48:49Z
---

# theory/models_computation/tao_power_rate/L15556_ordered_series_of_signed_currents

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15556_ordered_series_of_signed_currents/_proof|_proof]]: Count strict arrivals using a specified edge. Their first tilted
minimum gives a positive current with a bounded scaled moment.
Approximate two such currents by one ternary table times
different marks. Use residue, cube, and translate estimates
on the marks.

[[theory/models_computation/tao_power_rate/L15556_ordered_series_of_signed_currents/evidence/_index|evidence/]]: Compare strict visitor loads with the cut at the first minimum.
Check both signs of the inverse path construction, all trit
lifts at the chosen moduli, loop differences, and the paths
used to separate five from one.

[[theory/models_computation/tao_power_rate/L15556_ordered_series_of_signed_currents/sparse|sparse]]: Random inverse paths with widely separated odd sites give
ordinary convergence on every residue class and a cutoff
error of first norm at most two in the limit superior.
This construction works for either sign.

***

**Even ordinary convergence in every residue class and cancellation
against growing tables can leave a unit error on the indicator of
a component. One deleted arrow gives an example.**

## Statement

Use the shortcut $T(2n)=n$, $T(2n+1)=3n+2$ on positive integers.
Fix positive integers $m,v$ and put $b=\delta_m-\delta_v$.
A signed current assigns $j(x)\in\mathbb R$ to the arrow $x\to Tx$.
Set
$$
 \partial j(y)=j(y)-\sum_{Tx=y}j(x),\qquad
 R_Y=\partial(j\,1_{x\le Y})-b .
$$
There is a single $j$ with $\partial j=b$ at every site and all the
following properties. It lies in every $\ell^r$ for $r>1$.
For every periodic $f$ the series $\sum_x j(x)f(x)$ converges
in order of increasing $x$, with
$$
 \sum_x j(x)f(x)-\sum_x j(x)f(Tx)=f(m)-f(v).                     \tag{1}
$$
For large $Y$ the residual $R_Y$ is supported on $[Y/3,3Y]$ and
for some absolute $p>1$,
$$
 \sum_{Y<x\le2Y}|Yj(x)|^p+\sum_x |YR_Y(x)|^p\ll_{m,v}Y .          \tag{2}
$$
In particular $\|R_Y\|_1$ is bounded. We call this the diffuse
construction.

Take $B_Y=j$ or $R_Y$, and a fixed continuous $W$ compactly
supported in $(0,\infty)$, optionally multiplied by the indicator
of a fixed interval. Write $e(t)=\exp(2\pi i t)$. In each of the
following cases,
$$
        \sum_x B_Y(x)W(x/Y)F(x)=o(1)                            \tag{3}
$$
uniformly in the indicated tests, which may vary with $Y$.

- Take $F(x)=a(x\bmod Q)$ for any $|a|\le1$ and $1\le Q\le Y^\eta$
  with some absolute $\eta>0$.
- Take $F(x)=e(P(x))$ with arbitrary real coefficients and any
  fixed bound on the degree.
- Assuming the finite-place rational Subspace Theorem, for
  any sequence $Q=o(Y)$ take $F(x)=e(\alpha x)a(x\bmod Q)$
  with arbitrary real $\alpha$ and $|a|\le1$.

For smooth compactly supported $W$ without an interval restriction
and every $A>0$, the first test has error
$O_{A,W,m,v,\chi}((\ln Y)^{-A})$ for $Q\le Y^{\eta_A}$ with
some $\eta_A>0$ if we use $j$ or
$$
 R_Y^\chi=\partial(j\,\chi(x/Y))-b
$$
for any fixed smooth $\chi$ equal to one below one and zero
above two.

**One deletion.** When $(m,v)=(5,1)$ one can require $j(5)=0$.
Thus we can delete $5\to8$. Let $c(x)$ indicate that the original
orbit visits five, including time zero. Then
$\langle R_Y,c\rangle=-1$ for every $Y$. For $R_Y$, (3) fails
at $Q=\lceil4Y\rceil$ even with $\alpha=0$.

**Sparse comparison.** For either odd rule $(3x+\epsilon)/2$,
$\epsilon=\pm1$, there is a separate current with the same
divergence, $\ell^r$ membership, ordinary convergence, (1), and
residual support. Its support through $Y$ has size
$\exp(O(\sqrt{\ln Y}\ln\ln Y))$ or less. It has
$\limsup_Y\|R_Y\|_1\le2$ and satisfies (3) for $R_Y$ against
continuous $W$ times tables of any fixed period. The plus
deletion example holds here too. For the minus sign, five
and one already lie on separate cycles.

## What it says

By (2) any $o(Y)$ sites carry $o(1)$ absolute residual mass.
Thus the error in the deletion survives even when the boundary
cannot concentrate on a small set. For any bounded $c$ constant
along the arrows used by $j$, finite summation gives
$$
              \langle R_Y,c\rangle=c(v)-c(m).
$$
In the deletion the visitor indicator is constant on every
surviving edge, since the path from eight never visits five.
A table of period $\lceil4Y\rceil$ can read every site on the
band separately. Take $W=1$ there in scaled coordinates.
For the minus sign one is fixed and five cycles through seven
and ten.

## What it does not give

The current avoids an edge that the actual path from five to
one uses. The example does not separate their components on the
full plus graph. The polynomial test and the growing table test
are separate except for the stated linear phase. The rapid rate
is for smooth cutoffs.

## What was on file and what is new

[[theory/g0_cycles/L1130_hardy_cycle_transfer_obstruction/_index|L1130]]
constructs square-summable incoming flows on inverse trees.
[[theory/g2_divergence/L14500_critical_current_nonattainment/_index|L14500]]
addresses weighted quadratic cost for a prescribed imbalance.
[[theory/models_computation/tao_power_rate/L14315_ancestry_of_heavily_visited_integers/_index|L14315]]
cuts visitors at a tilted minimum and compares finite ternary
tables. Here the cut stops at a specified edge on the way to
a strict arrival. A common table controls the two positive
currents in first norm, permitting ordinary convergence of
their difference and the simultaneous tests above.

**The search behind "new".** On 2026-12-26 the ledger, theory,
research, and library pages were searched for incoming flows,
signed currents, strict arrivals, ordered periodic sums,
$\partial j$, $j(x)f(Tx)$, and $5\to8$. The search found no
such combination of ordered convergence, diffuse cancellation, and
a separating example. No outside literature search or claim
of priority is made.

## Standing

Recorded at tier 0. An Astra writer supplied both constructions
and the oscillatory tests in working notes. A separate Astra
reader independent of the writer and card author read the full
arguments. The author read the notes and derived the proofs
here, including the first-norm bound for the sparse comparison.
No independent verification record is filed.

**Dependency roles.** For the diffuse construction the proof
uses the strict counts, offset masses, and uniform row estimate
in `paper/parts/p04_backward_tree/first_arrivals_uniform.tex`
(`strict_size_law`, `strict_bands_measure`,
`strict_bands_convolution`), and the finite approximation
exponent in `paper/parts/p05_non_reaching_orbits/rising_blocks.tex`
(`lem_irrationality_log3_2`). The estimates used are stated in
the proof. [[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (1)]]
compares individual odd classes.
[[theory/models_computation/tao_power_rate/L13806_sharp_threshold_for_defects/_index|L13806]]
gives means for marks changing on finitely many arrows.
[[theory/models_computation/tao_power_rate/L14164_cube_averages_of_marks/_index|L14164]]
gives cube cancellation at fixed order.
[[theory/models_computation/tao_power_rate/L14137_marks_at_macroscopic_translates/_index|L14137]]
supplies the uniform pair limit only for the last test in (3).
It uses the
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place Subspace Theorem in Evertse and Ferretti (1.1)]]
over $\mathbb Q$ at infinity, two, and three for fixed forms
and dimension. The library checked the statement against the
print and imports the theorem without verifying its proof.
The card author read these inputs at statement level and uses
the repository results at author standing. The sparse argument
uses none of them.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15556_ordered_series_of_signed_currents/_proof|diffuse proof]] check the cut at the
first minimum, the order of the two table limits, and the passage
from smooth to sharp cutoffs. In the [[theory/models_computation/tao_power_rate/L15556_ordered_series_of_signed_currents/sparse|sparse proof]]
check the date rounding before summing a stage. The
[[theory/models_computation/tao_power_rate/L15556_ordered_series_of_signed_currents/evidence/_index|finite checks]] compare edge loads,
test date transitions, and check the paths for the deletion.

## Roadmap

The missing step for a prescribed start and one is control of
the actual component indicator. The
[[theory/models_computation/tao_power_rate/L15557_cost_of_crossing_a_cutoff/_index|sharp residual cost in L15557]]
quantifies the obstruction to deducing this control from (3).
