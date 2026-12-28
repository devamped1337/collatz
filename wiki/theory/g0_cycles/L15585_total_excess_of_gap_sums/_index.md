---
name: theory/g0_cycles/L15585_total_excess_of_gap_sums
desc: |
  The excess number of gap sums over the balanced count on
  a positive integer cycle is at least a constant times the
  odd period to the power 3/2 divided by the square root of
  its logarithm. The argument allows both signs of rational
  returns with a restricted denominator. Large excess remains open.
tags: []
sources: []
id: L15585
statement: |
  Use binary log. Take positive integral gaps g_i of least
  period p>1, A_0=0, A_(i+1)=A_i+g_i, S=A_p, s=S/p,
  g=gcd(S,p), u=p/g, ell=log(2p). For 0<l<p let J_l
  count i mod p with A_(i+l)-A_i different from floor(ls).
  Set D=sum_(0<l<p) J_l-p(p-g)/2 and rho=max(1/p,D/p^2).
  On positive integer cycles of the odd return map of least
  period p with these gaps, D >> p^(3/2)/sqrt(ell) for
  sufficiently large p, with an absolute implied constant.
  More generally fix C>0, assume p<S<2p, |S-p log 3|<=C ell,
  and take the p-periodic rational solution of
  2^g_i x_(i+1)=3x_i+1. Write |x_i|=X_i/Q in lowest terms.
  If rho<=ell^(-8), trim the lowest and highest floor(p sqrt(rho))
  values of y_i=A_i-is-min_j(A_j-js) per lap and let b be
  1/(2u) below the remaining minimum. Put
  T=max_i(log X_i+y_i-b) over all dates. For sufficiently
  large p, log Q<=9T/10 implies T rho >>_C 1/ell and
  D >>_C p^(3/2)/sqrt(ell). Consequently for sufficiently
  small c(C)>0 and large p, D<=c(C)p^(3/2)/sqrt(ell)
  implies log Q >>_C 1/sqrt(rho) under the slope hypotheses.
  [map: odd returns of 3x+1 on rationals of odd denominator]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15585_total_excess_of_gap_sums

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15585_total_excess_of_gap_sums/_proof|_proof]]: Trim the height distribution and record translated prefixes.
A determinant bounds the height of a second coordinate even
without a monic relation there. A degree bound forces the
two coordinates to be multiplicatively dependent.

[[theory/g0_cycles/L15585_total_excess_of_gap_sums/evidence/_index|evidence/]]: Check the logarithm certificate, the pair formula,
each choice of translation lengths, and a completed
determinant in the actual image lattice.

***

**On a positive integer cycle the total excess of cyclic gap
sums over the balanced count is $\gg p^{3/2}/\sqrt{\log(2p)}$
for large least odd period $p$.**

## Statement

Write $\log=\log_2$. Take positive integer gaps $g_i$ of
least period $p>1$ and extend $A_0=0$, $A_{i+1}=A_i+g_i$
to all integer indices. Put
$$
 S=A_p,\quad s=S/p,\quad g=\gcd(S,p),\quad u=p/g,\quad
 \ell=\log(2p).
$$
For $0<l<p$ let $J_l$ count dates $i$ modulo $p$ with
$A_{i+l}-A_i\ne\lfloor ls\rfloor$. Define
$$
 D=\sum_{l=1}^{p-1}J_l-\frac{p(p-g)}2,\qquad
 \rho=\max(1/p,D/p^2).
$$

**Integer cycles.** If the gaps are the halving counts
between successive odd sites of a positive integer cycle
of least odd period $p$, then for all sufficiently large $p$
$$
                       D\gg p^{3/2}/\sqrt\ell
$$
with an absolute implied constant.

**Rational returns.** Fix $C>0$. Suppose $p<S<2p$ and
$|S-p\log 3|\le C\ell$. Write $|x_i|=X_i/Q$ in lowest terms
for the unique periodic solution of
$2^{g_i}x_{i+1}=3x_i+1$. The denominator is common.
Suppose $\rho\le\ell^{-8}$ and put
$$
 y_i=A_i-is-\min_j(A_j-js).
$$
Delete the lowest and highest $\lfloor p\sqrt\rho\rfloor$
heights per lap, counting multiplicity. Let $b$ be $1/(2u)$
below the remaining minimum. Take the maximum
$$
 T=\max_i(\log X_i+y_i-b)
$$
over the entire lap, including deleted dates. For all
sufficiently large $p$ depending on $C$,
$$
 \log Q\le9T/10\quad\Longrightarrow\quad
 T\rho\gg_C 1/\ell,\qquad D\gg_C p^{3/2}/\sqrt\ell.
$$
Consequently under the slope hypotheses, for sufficiently
small $c(C)>0$ and large $p$,
$$
 D\le c(C)p^{3/2}/\sqrt\ell\quad\Longrightarrow\quad
 \log Q\gg_C 1/\sqrt\rho.
$$

## What it says

The baseline accounts for the two orientations of each
pair, including ties when the lag has integral mean. The
excess counts unordered pairs whose heights differ by at
least one, twice for integral differences and once otherwise.
The proof uses a narrow interval containing most heights.
A pair of unequal translation lengths allows us to record
many overlapping prefixes cheaply. Even if only the longer
direction supplies a monic polynomial, the shorter one
still controls the possible common roots.

## What it does not give

The bound concerns a sum over lags. It does not force a
lower bound of that order at any prescribed lag. The
argument allows excess of order $p^2$ and leaves the
existence of an extra positive cycle open.

## What was on file and what is new

The related lag excess argument in
[[theory/g0_cycles/L15373_lag_excess_and_denominators/_index|L15373(b)]] gives
$D/p^{67/50}\to\infty$ on integer cycles and treats
denominators and width separately. The exponent here
improves the conclusion on integer cycles without a
width hypothesis. The comparison for rational words
concerns the stated range near the critical slope.
The single-lag cancellation and multiplicative rank
tests concern different quantities.

**The search behind "new".** The comparison covered
the main and proposed claim registers, the working
arguments for repeated factors, cancellation of prime
powers, and ranks of site ratios, and later supplied
work on translated prefixes. The latter gives additional
conditional refinements. No outside priority is claimed.

## Standing

Proved at tier 0, recorded by Plasma AI. The supplied
research argument on asymmetric translation rectangles
gives the period bound, the real evaluation argument,
and the auxiliary estimates. A source referee using the
GPT-6.3 Astra model read that text independently of its
author and the card author. The referee identified a gap in the coverage
of the example checking the short-side determinant. The
example here uses actual columns in lattice coordinates.
The card author derived the proof from the supplied text,
simplified the parameter choices and the trace estimate,
and included the denominator consequence. The argument
uses no results on the complementary denominator range.
No formal proof or independent verification record is claimed.

**Dependency roles.** No other claim is required. The
proof includes the logarithm estimate and its two finite
checks, a repeated-node proof of a Mahler measure gap,
the Gaussian comparison following Breuillard and Varjú,
and the degree bound for a pair with one integral unit.
The comparisons above are contextual.

## How to verify

Read the [[theory/g0_cycles/L15585_total_excess_of_gap_sums/_proof|proof]],
especially the coverage of the three translation cases,
the completed determinant in the shorter direction, and
the treatment of simple residue pairs in the degree bound.
Run the [[theory/g0_cycles/L15585_total_excess_of_gap_sums/evidence/_index|integer checks]]
from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L15585_total_excess_of_gap_sums/evidence/main.py
~~~

## Roadmap

One route to a larger exponent would bound how often
short prefixes contain heights outside the trimmed interval.
The present argument charges each deviation to distant pairs
and does not exploit clustering of the exceptional dates.
