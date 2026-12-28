---
name: theory/g2_divergence/L16222_entropy_of_the_odd_multiplier
desc: |
  Bounding the conditional entropy of a multiplier improves
  the delay estimate on longer intervals. A normalized moment
  of the least unresolved unit grows at least as H^(1/64).
tags: []
sources: []
id: L16222
statement: |
  Use L16219. For every large integer d, a proportion at least
  3^(-d) 2^(11d/64) in every interval of 2^(11d+1) consecutive
  indices N>=3 satisfy A_N+1<=2^(N-d) and W_N>d/log_3(3/2).
  Each mean in L16219(3) is >> H^(1/64) uniformly on intervals
  of H consecutive N>=3. For B=2^b take V uniform on any
  nonempty set of v in [B,2B) with v=15 mod 24, and choose
  Z mod 2^t from the tilted parity law of (9v+1)/8+9vZ given
  V=v. For t>=b+10ceil(5b/4), Shannon entropy H(V|Z) is below
  0.198b for large b. [map: odd Syracuse S, positive shortcut T]
status: proved
tier: 0
depends_on:
- L16216
- L16219
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/g2_divergence/L16222_entropy_of_the_odd_multiplier

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L16222_entropy_of_the_odd_multiplier/_proof|_proof]]: Typical prefixes distinguish almost all competing slopes.
A binary entropy inequality bounds the information retained
by the common input.

[[theory/g2_divergence/L16222_entropy_of_the_odd_multiplier/evidence/_index|evidence/]]: Verify the initial word bijections and the strict numerical
margins in the entropy and moment estimates.

***

**Each observed part of the common input gives information
about the multiplier.** By counting this information over
successive blocks we can retain more of the gain from trying
many starting points.

## Statement

Write $T$ for the positive shortcut and $S$ for its odd
return. Thus $T$ halves even sites and takes odd $x$ to
$(3x+1)/2$. Let $B=2^b$ and take $V$ uniform on any
nonempty subset of the integers $v$ in $[B,2B)$ congruent
to 15 modulo 24. Given $V=v$, choose $Z$ modulo $2^t$
so the first $t$ departure parities of
$$
                     z_v=(9v+1)/8+9vZ
$$
are independent with odd probability $3/4$. These parities
determine $Z$ uniquely. With entropy in bits and $b$ a
sufficiently large integer,
$$
         t\ge b+10\lceil5b/4\rceil
          \quad\Longrightarrow\quad \mathcal H(V\mid Z)<0.198 b .
$$

Use the notation of
[[theory/g2_divergence/L16219_contact_at_the_least_unresolved_unit/_index|L16219]].
Here $A_N$ is the least start prime to six failing to reach
one inside the odd ceiling $3^N$. The delay $W_N$ counts
odd steps from index $\nu_2(A_N+1)$ until the orbit visits
a site reached from a smaller start prime to six, allowing
infinity. Put $\lambda=\log_3(3/2)$ and $\theta=\log_2 3$.
For every sufficiently large integer $d$, in every interval
of $2^{11d+1}$ consecutive integers $N\ge3$ a proportion
at least $3^{-d}2^{11d/64}$ satisfy
$$
                A_N+1\le2^{N-d},\qquad W_N>d/\lambda .
$$
On any interval of $H$ consecutive $N\ge3$ with $H$ large,
each of
$$
   \left(\frac{2^N}{A_N+1}\right)^\theta,\qquad
   (3/2)^{W_N},\qquad \left(2^N m_{3^N}(0)\right)^\theta
$$
has mean $\gg H^{1/64}$. The mass is the largest initial
weight outside the class of one from
[[theory/models_computation/tao_power_rate/L16216_entrance_mass_of_an_unresolved_class/_index|L16216]].

## What it says

A fixed multiplier gives a candidate trajectory for one
ceiling. Noise in the observed input makes the identity
of the multiplier uncertain. The entropy bound limits how
much the successes for different multipliers can overlap.

## What it does not give

The lower bound is for a fraction that tends to zero with
$d$. The number of distinct minima may remain bounded.
The proof gives no upper estimate for any of the three means.

## What was on file and what is new

The construction begins with Muralidhara Subbarao's
[[../library/subbarao_2026_collatz_companion/theorem_18_3|least unresolved unit]].
L16219 uses shorter intervals and one exact parity count.
Here a measure biased toward a high count gives a stronger
frequency estimate on longer intervals. The argument does
not require separate control of every pair of multipliers.

## Standing

Proved, tier 0. We use the common input and the implication
from an excursion to a delay from L16219, and the lower
mass bound of L16216. The entropy calculation is independent
of the multiplicity estimate of L16221. An independent
reader (GPT-6) checked the argument from the definitions,
recomputed the constants, and tested the conditional laws
and the affine lifts. The estimate for the mass mean uses
L16216 as stated.

## How to verify

Check the information from the beginning of a block and
the number of retained low bits of the common input. The
[[theory/g2_divergence/L16222_entropy_of_the_odd_multiplier/evidence/_index|checks]]
use rational comparisons for the constants.

## Roadmap

The entropy loss is an upper bound on the cost of
multiplicity. A sharper description of how the predictions
are distributed would tighten the frequency estimate.
