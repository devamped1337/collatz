---
name: theory/models_computation/tao_power_rate/L16215_strict_arrivals_below_a_ceiling
desc: |
  At prescribed central dates there are many first visits
  whose interior stays between two exponential bounds.
  The starts can be required to be odd and prime to three.
tags: []
sources: []
id: L16215
statement: |
  For positive shortcut T fix A,c'>0 and 0<lambda<1-(log_2 3)/2.
  Uniformly over positive integer y prime to 3 and integers n,H
  with |H-2n|<=A sqrt(n), n large, set N=H-n log_2 3. For
  2^(-c' sqrt n)<=zeta<=1/4 and an arbitrary class modulo any
  odd q<=2^(rho H) for some fixed rho>0, at least
  c zeta 2^N/(q sqrt(n)) starts x in the class with x=1 mod 4
  satisfy (y-zeta)2^N<x<y 2^N, T^H x=y with n odd departures,
  T^t x>2^((H-t)/16)y for 0<=t<H and T^t x<2^(-lambda t)x for
  2<=t<=H. The upper exponent cannot reach 1-(log_2 3)/2.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/models_computation/tao_power_rate/L16215_strict_arrivals_below_a_ceiling

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16215_strict_arrivals_below_a_ceiling/_proof|_proof]]: Use the initial segment in T4 to start a descent. At each
later block, an upper bound for the number of paths with
a bad block follows from two interval counts.

[[theory/models_computation/tao_power_rate/L16215_strict_arrivals_below_a_ceiling/evidence/_index|evidence/]]: Compare the interval search with backward paths using
exact heights for six odd and even targets.

***

**Both the target and the upper bound on the path can be
prescribed.** The odd starting site must rise on its first
shortcut step. We exclude that step from the upper bound.

## Statement

Let $T$ be the shortcut, halving even sites and sending odd
sites $x$ to $(3x+1)/2$. Write $J_H$ for the count of odd
departures through the first $H$ steps, $\theta=\log_2 3$.
Fix $A,c'>0$ and $0<\lambda<\gamma=1-\theta/2$. There
exist $\rho_0,c>0$ such that for $y$ prime to three, $n$
sufficiently large, and
$$
 |H-2n|\le A\sqrt n,\qquad N=H-\theta n,\qquad
              2^{-c'\sqrt n}\le\zeta\le1/4 ,
$$
the following holds in every class modulo any positive odd
$q\le2^{\rho_0 H}$. At least $c\zeta2^N/(q\sqrt n)$ starts
$x\equiv1\bmod4$ in that class satisfy
$$
 \begin{gathered}
 (y-\zeta)2^N<x<y2^N,\qquad T^Hx=y,\qquad J_H(x)=n,\\
 T^t x>2^{(H-t)/16}y\quad(0\le t<H),\\
 T^t x<2^{-\lambda t}x\quad(2\le t\le H).
 \end{gathered}
$$
The exponent $\lambda$ cannot reach $\gamma$.
In particular, for any fixed $B\ge0$ and $X/y$ sufficiently
large, put $u=\log_2(X/y)$ and $\alpha=2-\theta$. There are
$\gg_B X/y$ such first visits from starts prime to six, with
$\lambda=1/16$, $\zeta=1/4$, and
$$
 3X/8<x\le X,\qquad
 u/\alpha+B\sqrt u\le n\le u/\alpha+(B+1)\sqrt u .
$$
Every odd site up to and including the arrival at $y$ is at most $X$.

## What it says

The number of odd steps can be delayed by any fixed multiple
of the square root of the logarithmic size ratio. A positive
fraction on the scale $X/y$ still make a first visit below
the odd ceiling.

## What it does not give

The constants are uniform in the target. There is no claim
that they are uniform in the fixed data. The small-modulus
input allows effective thresholds in principle. No numerical
value is extracted.

## What was on file and what is new

The paper's T4 gives the first height inequality and allows
a prescribed initial segment. The second inequality controls
all later rises, including rises beyond that segment. This
addresses the requirement in Muralidhara Subbarao's
[[../library/subbarao_2026_collatz_companion/equation_17_1|finite interval question]]
that the path must stay inside the interval.

## Standing

Proved, tier 0. The input is the paper's first-visit supply
theorem T4 in its small-modulus range, with a prescribed initial
binary segment. The elementary progression calculation
and the count of discarded paths are given in the proof.

## How to verify

In the proof, check the number of lifts at a failed block.
The exponent for the remaining path exceeds the block length.
The [[theory/models_computation/tao_power_rate/L16215_strict_arrivals_below_a_ceiling/evidence/_index|finite checks]]
use integer comparisons for both inequalities. Independent
mathematical readers (GPT-6) checked the two height bounds,
the prescribed residue counts, and the finite examples.

## Roadmap

Apply both bounds in estimating the
[[theory/models_computation/tao_power_rate/L16216_entrance_mass_of_an_unresolved_class/_index|mass of an unresolved class]]
without subtracting an error term from its lower bound.
