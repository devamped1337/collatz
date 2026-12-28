---
name: theory/models_computation/tao_power_rate/L15800_distribution_of_first_site_masses
desc: |
  Choose a site uniformly through the target and scale its
  first-entry probability by the target size. The limiting
  distribution has mass two thirds at zero and a density on
  the positive half-line, independent of the initial interval.
tags: []
sources: []
id: L15800
statement: |
  Use T(2x)=x,T(2x+1)=3x+2 on positive integers. Fix
  0<=a<b, let integral Y and X/Y tend to infinity and draw
  a uniform integer in (aX,bX]. Let p_Y(y) be the probability
  of first entering [1,Y] at y at any date, zero allowed.
  Keep absence separate. On (1/2,1) times Z_3 with ordinary
  length times Haar probability there is a nonnegative
  integrable function F, independent of a,b, of integral one.
  For every Lipschitz f on [0,infinity),
   (1/Y) sum_(Y/2<y<=Y) f(Y p_Y(y)) -> integral f(F).
  Including the lower half adds f(0)/2 in the limit.
  F(r,u)>0 exactly for ternary units u up to null sets.
  On units it is bounded away from zero almost everywhere.
  Its positive values have absolutely continuous distribution.
  The full limiting law has mass 2/3 at zero. Every o(Y)
  sites capture o(1) probability. There are bounded F_K
  on (1/2,1] times Z_3, increasing to F almost everywhere,
  with L1 error O((K+1)exp(-cK)) and
   limsup sum_(Y/2<y<=Y) |p_Y(y)-F_K(y/Y,y)/Y|
     <= C(a,b)(K+1)exp(-cK)
  for fixed integers K>=1 and absolute c>0. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13814]
created: 2026-12-27T00:28:47Z
updated: 2026-12-27T05:04:27Z
---

# theory/models_computation/tao_power_rate/L15800_distribution_of_first_site_masses

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15800_distribution_of_first_site_masses/_proof|_proof]]: Partition at the last odd record. Pass from finite inverse
words to a function of real position and ternary digits.
Differentiate on each real section to prove absolute continuity.

[[theory/models_computation/tao_power_rate/L15800_distribution_of_first_site_masses/evidence/_index|evidence/]]: Check the tilted record, reverse congruences and one-odd
witnesses at all six unit residues modulo nine.

***

**Choose a site uniformly in the target interval. Its first-entry
probability, scaled by the size of the target, has a limiting law
with mass two thirds at zero and a density on the positive half-line.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers and
binary logarithms. Fix $0\le a<b$. For $Y$ a positive
integer with $Y,X/Y\to\infty$, let $p_Y(y)$ be the
probability that the first entry in $[1,Y]$ from a uniform
integer in $(aX,bX]$ occurs at $y$, with time zero allowed.
Keep absence as a separate symbol. Set
$\Omega=(1/2,1)\times\mathbb Z_3$ with ordinary length
times Haar probability.

There is a single nonnegative integrable $F$ on $\Omega$,
independent of $a,b$, such that $\int_\Omega F=1$ and,
for every Lipschitz $f$ on $[0,\infty)$,
$$
 \begin{aligned}
 \frac1Y\sum_{Y/2<y\le Y} f(Yp_Y(y))
      &\longrightarrow\int_\Omega f(F),\\
 \frac1Y\sum_{1\le y\le Y} f(Yp_Y(y))
      &\longrightarrow\tfrac12 f(0)+\int_\Omega f(F).
 \end{aligned}                                                   \tag{1}
$$
Unbounded Lipschitz tests are allowed. Up to null sets,
$F(r,u)>0$ exactly for $u$ prime to three. On this set
$F$ is bounded below by an absolute positive constant.
Its distribution
on the positive half-line is absolutely continuous. In the
second line the limiting measure has mass $2/3$ at zero
and mass $1/3$ on the positive half-line. In particular
every choice of $o(Y)$ sites captures $o(1)$ probability.

More precisely, there are bounded approximations $F_K$
given by (9) of the [proof](_proof.md), determined by
finite words and a continuous function of ternary digits,
with $0\le F_K\uparrow F$ and, for an absolute $c>0$,
$$
 \begin{aligned}
   \|F-F_K\|_1&\ll (K+1)e^{-cK},\\
   \limsup_{Y,X/Y\to\infty}\sum_{Y/2<y\le Y}
   |p_Y(y)-F_K(y/Y,y)/Y|&\ll_{a,b}(K+1)e^{-cK}.
 \end{aligned}                                                   \tag{2}
$$
Use the same finite sum at $r=1$. An integer in a ternary
coordinate is represented by its residues at every depth.

## What it says

The second limit samples a site uniformly in the target,
then looks up its probability. The probability of actually
landing at a typical uniform site can be very small. At the
lower half of the target, for example, any first entry
must occur at time zero. An odd step increases the site
and halving from above $Y$ stays above $Y/2$.

## What it does not give

The atom at zero is an atom of a limiting distribution.
For $a=0$ every site has positive probability at every
sufficiently large finite scale. The limiting law does
not decide whether every start eventually reaches one.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13822_parities_at_first_entrance/_index|L13822]] gives lower and upper bounds for the mass of sets
on the upper half and studies the parities after arrival.
[[theory/models_computation/tao_power_rate/L15067_two_clocks_and_the_first_site/_index|L15067]] gives the local law of the two clocks in terms
of the actual first-site masses. [[theory/models_computation/tao_power_rate/L14159_rate_of_first_entrance_into_a_finite_set/_index|L14159]] compares site
laws at different starting scales. Here the scaled masses
themselves have a law with an absolutely continuous
positive part. The approximation works for arbitrarily
slow $X/Y\to\infty$.

The comparison used the first entrance, strict arrival,
tilted minimum and local clock entries in the register
and their proofs. No outside priority claim is made.

## Standing

Proved at tier 0. No independent verification is filed.

The authors used GPT-6.3 Astra in joint work on the statement
and proof. A separate reader using the same model examined the
strict record partition, limiting mass and absolute continuity
independently of the writers and the card author. The card
author derived the argument in full, including the revisions. No
step rests solely on a reading report.

**Dependency roles.** We use the strict coefficients and
inverse-row estimate from [[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814]], and tightness of the
first tilted minimum from [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]. The choice of a last
strict odd record follows [[theory/models_computation/tao_power_rate/L13822_parities_at_first_entrance/_index|L13822]]. The needed delay
bound is derived here for the full range of scales.

## How to verify

Read the [proof](_proof.md), including the factor two
from initial halvings and the argument on inverse images
of null sets. From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15800_distribution_of_first_site_masses/evidence/main.py
```

The [evidence page](evidence/_index.md) describes the checks.

## Roadmap

No mathematical obligation remains for this statement.
