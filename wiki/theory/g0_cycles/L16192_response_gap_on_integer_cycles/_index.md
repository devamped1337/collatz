---
name: theory/g0_cycles/L16192_response_gap_on_integer_cycles
desc: |
  On growing nontrivial positive integer cycles the overlap between
  the normalized row and column energies of the cyclic inverse stays
  below the mechanical rational limit by more than 0.0026.
tags: []
sources: []
id: L16192
statement: |
  On positive rationals of odd denominator let 2Tx=3^w x+w, w the
  parity of the reduced numerator. Use a least lap x_i of length S
  with p ones. Set m_i=3^(w_i)/2 and K the inverse of the cyclic
  operator u_i-sqrt(m_(i-1))u_(i-1). Let P_i and Q_i be the sums
  of squares in row i and column i of K respectively, each divided
  by the sum of squares of all entries. Put D_i=4x_i+2,
  A=sqrt((sum D_i)(sum 1/D_i))/S, R=3^p/2^S, C=2/(sqrt(3) ln 3)
  and O=sum sqrt(P_i Q_i). Then P_i=D_i/sum D_j and
  sqrt(R)/A<=O<=1/(sqrt(R) A).
  On positive integer laps other than {1,2}, max P_i/min P_i>3.98
  and along any such sequence with S tending to infinity,
  limsup O <= 1/(C+0.003) < 1/C-0.0026. Along upper continued
  fraction convergents S/p of log2(3), the rational laps with
  bits floor((i+1)p/S)-floor(ip/S) have O tending to 1/C.
  The auxiliary reflection formula uses real r different from 1.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L16191]
created: 2026-12-27T11:51:49Z
updated: 2026-12-27T11:55:10Z
---

# theory/g0_cycles/L16192_response_gap_on_integer_cycles

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L16192_response_gap_on_integer_cycles/_proof|_proof]]: Cyclic delay products give the response ratio. Distinct short words
on integer laps force a gap from the mechanical limit.

[[theory/g0_cycles/L16192_response_gap_on_integer_cycles/evidence/_index|evidence/]]: Check the delay recurrence, Green row and column estimates,
and the constants in the overlap bound.

***

**The normalized row and column energies have strictly less
limiting overlap on nontrivial positive integer cycles than
along a sequence of mechanical rational cycles.**

## Statement

Take a least lap $x_i$ of length $S$ on positive rationals of odd
denominator under $2Tx=3^w x+w$, where $w$ is the parity of the
reduced numerator. Write $p=\sum w_i$ and $m_i=3^{w_i}/2$. Let
$K$ invert the cyclic operator
$$
 u\longmapsto (u_i-\sqrt{m_{i-1}}u_{i-1})_i.
$$
Write $P_i,Q_i$ for the sums of squares in row $i$ and column $i$
of $K$, respectively, each divided by $\sum_{j,k}K_{jk}^2$. Put
$$
 \mathcal D_i=4x_i+2,\qquad
 \mathcal A=\frac{\sqrt{(\sum_i\mathcal D_i)(\sum_i1/\mathcal D_i)}}S,
 \qquad R=\frac{3^p}{2^S},\qquad C=\frac2{\sqrt3\ln3}.
$$
Then
$$
 P_i=\frac{\mathcal D_i}{\sum_j\mathcal D_j},\qquad
 \frac{\sqrt R}{\mathcal A}\le
 \mathcal O=\sum_i\sqrt{P_iQ_i}\le\frac1{\sqrt R\,\mathcal A}.
$$
The auxiliary reflection calculation at $w=1$ for
$(w-r)/(1-rw)$ requires real $r\ne1$.

On positive integer laps other than $\{1,2\}$,
$\max P_i/\min P_i>3.98$. Along any sequence of these laps with
$S\to\infty$,
$$
 \limsup\mathcal O\le(C+0.003)^{-1}<C^{-1}-0.0026.
$$
In contrast, for upper continued fraction convergents $S/p$ to
$\log_2 3$, the rational laps with mechanical words
$w_i=\lfloor(i+1)p/S\rfloor-\lfloor ip/S\rfloor$ have
$\mathcal O\to C^{-1}$.

## What it says

Large overlap bounds the total delay. On an integer cycle this
makes nearly every short outgoing word distinguish its starting
site. The cost of that many distinct words forces a gap even
after normalization by the total energy.

## What it does not give

The overlap estimate is asymptotic. It neither excludes a single
integer cycle nor bounds the overlap of all rational cycles by
the integer limit.

## What was on file and what is new

The odd-site spread from
[[theory/g0_cycles/L15504_adaptive_slices_for_odd_spread/_index|L15504]]
also forces large row contrast under its hypotheses. The overlap
uses every row and column. The estimate here places $0.003$
inside the reciprocal by counting rounded delay sequences.

## Standing

Proved, tier 0. The [proof](_proof.md) derives the cyclic inverse,
the cost estimate and the rational limit from the working notes
on delay and response. A GPT-6.3 Astra reader independent of the
source and card writers checked the source derivation, including
the integral estimates, taking the common numerical certificates
and control data as inputs. No formal verification is filed.

**Dependency roles.**
[[theory/g0_cycles/L16191_spread_from_eight_sums/_index|L16191]]
supplies the floor and spread, prefix congruence, vanishing
excess, logarithm estimate and uniform rotation averaging.

## How to verify

Check the arc orientation in the inverse, the common normalization
in (10) and the loss from omitted starting sites. From the
repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L16192_response_gap_on_integer_cycles/evidence/main.py
~~~

The [finite checks](evidence/_index.md) cover the delay recurrence,
arc products and energy constants. Finite words do not establish
the limiting gap.

## Roadmap

An exclusion by overlap would require a conflicting lower
bound for the same integer profiles. The mechanical sequence
only supplies a comparison on rational grids.
