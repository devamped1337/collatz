---
name: theory/g2_divergence/L16102_odd_visits_to_polynomial_bands
desc: |
  At least a limiting fraction 1/2002 of odd dates in each
  late dyadic interval of an escape lie outside any fixed
  quadratic band of ratio 3.8. The elementary estimate allows
  excursions below the band and gives a test for other powers.
tags: []
sources: []
id: L16102
statement: |
  On positive odd integers let S(y)=(3y+1)/2^v_2(3y+1).
  Use binary logs, theta=log 3, p=theta-1, and binary entropy
  H_2. Fix A,c>0, 2<=R<=4, 0<u<1/2, d=log(R/2), and
  F(d)=d-(1-p)max(d-p,0). If A(F(d)+H_2(u)+2u)<theta,
  then on any sequence of pairwise distinct S-site segments
  y_N,...,y_(2N) as N tends to infinity, the liminf of
  #{N<=j<=2N : y_j outside [c j^A,Rc j^A]}/N is at least
  u/(1+2u). Distinctness is within each segment only.
  This applies to escapes. For A=2 and R=19/5 one can take
  u=1/2000, giving 1/2002.
  For E_j=floor(j theta-2 log(1+j/10)), j>=0, the successive
  differences e_j lie in {1,2}. Every finite prefix occurs
  from arbitrarily large odd positive starts and the infinite
  word has a two-adic start. For every real Y>0 the recurrence
  2^e_j y_(j+1)=3y_j+1 from y_0=Y escapes with sum 1/y_j<=11/Y.
  No single positive odd integer realizes this entire valuation
  word. [map: odd Syracuse]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g2_divergence/L16102_odd_visits_to_polynomial_bands

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L16102_odd_visits_to_polynomial_bands/_proof|_proof]]: Inside endpoints control the whole window from below.
Use irrational rotation to count the choices of integer
levels at visible dates, and positive compositions to
fill the omitted intervals.

[[theory/g2_divergence/L16102_odd_visits_to_polynomial_bands/evidence/_index|evidence/]]: Verify the quadratic rate, the cost of omitted runs, the endpoint
residue formula, and finite ordinary lifts of the test word.

***

**Every positive odd escape spends a positive fraction of
late dates outside each quadratic band of ratio $3.8$.**

## Statement

Let $S(y)=(3y+1)/2^{v_2(3y+1)}$ on positive odd integers.
Use binary logs, $\theta=\log3$, $p=\theta-1$, and
$H_2(u)=-u\log u-(1-u)\log(1-u)$. Fix $A,c>0$,
$2\le R\le4$, and $0<u<1/2$. Put
$$
 d=\log(R/2),\qquad F(d)=d-(1-p)\max(d-p,0).
$$
Assume $A(F(d)+H_2(u)+2u)<\theta$. For any sequence
of segments $y_N,\ldots,y_{2N}$ of $S$ with distinct
sites within each segment,
$$
 \liminf_{N\to\infty}
 \frac{\#\{N\le j\le2N:y_j\notin[cj^A,Rcj^A]\}}{N}
 \ge\frac{u}{1+2u}.
$$
The segments may come from an escaping orbit, since a
repeat would force periodicity thereafter. For $A=2$ and
$R=19/5$, take $u=1/2000$ to get $1/2002$.

For $j\ge0$ put $E_j=\lfloor j\theta-2\log(1+j/10)\rfloor$,
$e_j=E_{j+1}-E_j$. These exponents lie in $\{1,2\}$.
Every finite prefix occurs at arbitrarily large positive
odd integers, and a two-adic start realizes the full word.
For every real $Y>0$ the recursion $2^{e_j}y_{j+1}=3y_j+1$
from $y_0=Y$ tends to infinity with
$\sum_{j\ge0}1/y_j\le11/Y$. No positive odd integer has
the whole word as its successive valuations.

## What it says

For $R>3$, some phases of the rotation allow two integer
levels at each of two successive dates. Positive
halving counts forbid one of the four joint choices.
This saving yields the quadratic example. The final word
illustrates why real growth, a small reciprocal sum, and
consistent finite parity conditions do not ensure a single
ordinary integer start.

## What it does not give

Dates outside the band can fall on either side.
The estimate does not exclude all escapes or all orbits
of quadratic order.

## What was on file and what is new

L13714(a1) gives the all-alphabet strip entropy.
L14495 counts exceptions in bands of ratio through
$2.821$ with a lower bound throughout the segment.
L13503 and L13504 treat fixed band systems, reaching
wider ratios on the Subspace Theorem. Here a terminal
inside site controls the errors on each short window.
The band can move with the date and the loss fraction
is explicit without a Diophantine input.

**The search behind "new".** The comparison used the ledger,
theory and research indexes, research text, and library cards
for polynomial escape, moving bands, and the fraction
$1/2002$. No outside priority search was made.

## Standing

Author-recorded at tier 0. The GPT-6 card author read
the working argument on polynomial escape and derived
the window count, the bound for distinct finite segments,
and the test word. The finite tests are author checks.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** No other claim is used. The level
count is derived directly.

## How to verify

In the [proof](_proof.md), check the lower bound from the
terminal site, the disjoint pairs of phases, and the
cost of every omitted run. The
[finite checks](evidence/_index.md) test the explicit
inequalities, endpoint coding, and finite prefixes.

## Roadmap

The lower bound is complete. It leaves uncontrolled
trajectories that spend enough time outside each band.
