---
name: theory/g0_cycles/L16196_roots_and_odd_range
desc: |
  For ceiling words under either of two degree conditions,
  a small denominator forces a large log range. The range
  also depends on how many residual roots lie near one.
  Every sufficiently long nontrivial positive integer cycle
  in least period has residual degree above p^(8/41) or odd
  log range above p^(4/41).
tags: []
sources: []
id: L16196
statement: |
  Write lg=log_2 and theta=lg 3. Take a cyclic word of p>=1
  positive integer gaps g_i, A_j=sum_(0<=i<j) g_i, S=A_p,
  d=gcd(p,S), P=p/d, U=S/d. Require S=ceil(p theta).
  For 0<=j<p put E_j=P A_j-U j, e=min E_j, W=max E_j-e.
  Let R be sum_j Z^(E_j-e) after dividing out all monic
  cyclotomic factors with multiplicity, retaining content.
  Put r=deg R. The periodic rational solution x_j of
  2^g_j x_(j+1)=3x_j+1 has x_0=N/D, D=2^S-3^p,
  N=sum_j 2^A_j 3^(p-1-j), common denominator Q=D/gcd(D,N)
  and odd log range H=lg((max x_j)/(min x_j)).
  Asymptotics are for p tending to infinity, uniform in d.
  Fix 0<epsilon<1 and 0<delta<1. Write M(R) for the absolute
  leading coefficient times the product of max(1,|alpha|)
  over roots of R. Let m count roots in |1-alpha|<=P^(-1+delta).
  Both root counts use multiplicity.
  (a) Assume either of the following pairs of hypotheses.
  (i) r<=(1-epsilon) theta P/lg(pd) and
  lg Q < theta (1-sqrt(1-epsilon)) P/2.
  (ii) lg M(R)<=1, r<=(2 theta-2-epsilon) P/lg 7 and
  lg Q < epsilon P/2.
  Then (1+sqrt(r))(H+1)>=P^(1-o(1)) and
  (1+m)(H+1)>=P^(1-o(1)).
  (b) If r=o(P/lg p) and H+1<=P^(1/2-epsilon), then
  lg Q >= (theta-o(1)) P.
  (c) Use T(2v)=v, T(2v+1)=3v+2 on positive integers.
  For any cycle other than {1,2} in least period, take
  g_i to be successive odd-to-odd shortcut durations over
  one lap. The word is primitive, Q=1, all sites are at least
  9*2^15 and 0<S-p theta<961961093871/10^12, so the ceiling
  holds. For sufficiently large p, r>p^(8/41) or H>p^(4/41).
  [map: shortcut T on integers and rationals of odd denominator]
status: proved
tier: 0
depends_on: [L16194, L16195]
created: 2026-12-27T11:51:07Z
updated: 2026-12-27T11:55:10Z
---

# theory/g0_cycles/L16196_roots_and_odd_range

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L16196_roots_and_odd_range/_proof|_proof]]: A lattice choice bounds the common divisor at order one.
Radial integration then forces a large range and concentrates
residual roots near one when the denominator is small. A separate
estimate on integer cycles proves the ceiling condition.

[[theory/g0_cycles/L16196_roots_and_odd_range/evidence/_index|evidence/]]: Check the finite descent, date sum, rotated words and edited paths.

***

**A small return denominator at low residual degree forces a wide range of odd sites, especially when few residual roots are close to one.**

## Statement

Put $\lg=\log_2$ and $\theta=\lg 3$. Take a cyclic word of $p\ge1$ positive integer gaps $g_i$. Define

$$
 A_j=\sum_{0\le i<j}g_i,\quad S=A_p,\quad
 d=\gcd(p,S),\quad P=p/d,\quad U=S/d.
$$

Require the ceiling $S=\lceil p\theta\rceil$. For $0\le j<p$ put $E_j=PA_j-Uj$, $e=\min_j E_j$, $W=\max_j E_j-e$. Divide all monic cyclotomic factors out of $B(Z)=\sum_{j<p}Z^{E_j-e}$ with multiplicity, retaining content in the residual polynomial $R$. Let $r=\deg R$.

The periodic solution of $2^{g_j}x_{j+1}=3x_j+1$ has positive rational odd sites with $x_0=N/D$, common reduced denominator $Q$ (written $Q_w$ in the proof) and binary log range $H$, where

$$
 D=2^S-3^p,\quad N=\sum_{j<p}2^{A_j}3^{p-1-j},\quad
 Q=D/\gcd(D,N),\quad H=\lg\frac{\max_j x_j}{\min_j x_j}.
$$

All asymptotics are as $p\to\infty$, uniformly in $d$ subject to the stated conditions.

Fix $0<\epsilon<1$ and $0<\delta<1$. For $R(Z)=a\prod_i(Z-\alpha_i)$ define the Mahler measure and the local count by

$$
 \mathcal M(R)=|a|\prod_i\max(1,|\alpha_i|),\qquad
 m_\delta=\#\{i:|1-\alpha_i|\le P^{-1+\delta}\}.
$$

Count roots with multiplicity throughout.

**(a)** Suppose one of the following two sets of inequalities holds.

* $r\le(1-\epsilon)\theta P/\lg(pd)$ and $\lg Q<\theta(1-\sqrt{1-\epsilon})P/2$.
* $\lg\mathcal M(R)\le1$, $r\le(2\theta-2-\epsilon)P/\lg 7$ and $\lg Q<\epsilon P/2$.

Then

$$
 (1+\sqrt r)(H+1)\ge P^{1-o(1)},\qquad
 (1+m_\delta)(H+1)\ge P^{1-o(1)}.
$$

**(b)** If $r=o(P/\lg p)$ and $H+1\le P^{1/2-\epsilon}$, then $\lg Q\ge(\theta-o(1))P$.

**(c)** Use $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers. On a cycle other than $\{1,2\}$ in least period let $g_i$ be the successive numbers of shortcut steps from one odd site to the next over one lap. The gaps form a primitive word, $Q=1$, every site is at least $9\cdot2^{15}$ and

$$
 0<S-p\theta<961961093871/10^{12}.
$$

Thus the ceiling holds. For all sufficiently large odd counts $p$ on such cycles,

$$
 r>p^{8/41}\quad\text{or}\quad H>p^{4/41}.
$$

## What it says

In (a), if $m_\delta\le P^{1/2-\nu}$ for fixed $0<\nu\le1/2$, then $H+1\ge P^{1/2+\nu-o(1)}$. Conversely, a range $H+1\le P^{1/2+o(1)}$ under the small-denominator hypotheses requires at least $P^{1/2-o(1)}$ residual roots in every such disk with fixed $\delta$.

The [proof](_proof.md) chooses a lattice point in a diamond to control the residual contribution to cancellation. In the second case a single binomial works because the measure is small. Radial integration bounds the contribution from the remaining cyclotomic factors. Splitting the residual roots by distance from one sharpens this last estimate.

## What it does not give

The root restriction requires the corresponding denominator inequality in (a). There is no uniform assertion as $\delta$ approaches either endpoint. Large degree or a large excursion remains possible. The denominator of a word alone does not identify supplied labels as a native integer cycle. Every edge must satisfy the exact equation on that grid.

## What was on file and what is new

[[theory/g0_cycles/L15502_cycles_and_escaping_components/_index|L15502]] already gives a smaller margin on integer cycles. The separate ceiling calculation here uses only the stated descent range. [[theory/g0_cycles/L15927_spacing_at_cycle_crossings/_index|L15927]] constrains spacings in integer cycles. Here the degree and local root tests also apply to rational returns on the ceiling without primitivity or a restriction on the common divisor.

## Standing

Proved, tier 0. The statement and argument adapt internal notes on residual degree, radial estimates and the odd range. The card author derived the lattice estimate, circle bound, radial split and cycle implication at the stated finite descent and arithmetic inputs. A GPT-6.3 Astra reader independent of the source writer and card author examined the source arguments and verifier logic, taking the finite totals as inputs. That reading did not include a replay or review of this adaptation.

**Dependency roles.** [[theory/g0_cycles/L16194_two_logarithms_and_reduced_period/_index|L16194]] controls the reduced period and supplies the strict exponent margin for (c). The [[theory/g0_cycles/L16195_active_phases_and_denominator_growth/_proof|return algebra and resultant]] of [[theory/g0_cycles/L16195_active_phases_and_denominator_growth/_index|L16195]] supply the base divisor, range comparison, measure estimate and identity-order nonvanishing. Its short-width hypothesis is unnecessary for those steps.

## How to verify

Check the two degree thresholds separately in (19) through (21). In (28) verify that the two error powers are strictly below one for fixed $\delta$. For (c) check the date partition over a least lap and the separate unit counts in the two bands. Run the [finite checks](evidence/_index.md) from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L16196_roots_and_odd_range/evidence/main.py
~~~

The descent and octave estimates certify the numerical inputs for the ceiling. The alternate rules and edited chains test why labels, exact edges and closure matter. The finite samples cannot decide the eventual degree alternative.

## Roadmap

Excluding every candidate in [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]] would still require ruling out both alternatives in (c) or a separate obstruction. The argument concerns closed returns and supplies no exclusion of escape.
