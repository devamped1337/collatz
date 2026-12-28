---
name: theory/g0_cycles/L15415_multipliers_in_rational_intervals
desc: |
  In an arbitrary real interval, count rational starts for which
  the shortcut multiplier stays above a prescribed floor. The
  exponent depends on the relative sizes of the interval and
  denominator. Neither periodicity nor injectivity is required.
tags: []
sources: []
id: L15415
statement: |
  Use T(x)=x/2 or (3x+1)/2 by parity of the reduced numerator
  on rationals of denominator prime to six. Let D,X>=1,
  M=D^2 X, m=log_2 M and eta=10^(-9). In any interval of
  length X count reduced x of denominator d in [D,2D),
  gcd(d,6)=1, with 3^J_i/2^i>=M^(-eta) for all integers
  0<=i<=ceil(c m), where J_i counts odd departures before
  date i. Uniformly in D,X and the interval, the count is
  (a) O(M^.95) for c=1.14, and O(D^1.5 X^.95) for c=2.01
  and X>=M^.84.
  (b) Under W of L15414, the composite Weil bound, for c=1.14
  it is O(D^(2*.9433) X^.961), and O(M^.9433) if X<=M^.4.
  (c) Under H of L15414, the normalized Hecke norm bound at
  powers of two for levels Q^2 with Q a power of three, for
  c=1.31 it is O(D^(2*.93523) X^.967), and O(M^.93523 X^.024)
  if X<=M^.48.
  [map: shortcut T on rationals]
status: proved
tier: 0
depends_on: [L15414]
created: 2026-12-26T08:11:36Z
updated: 2026-12-26T08:11:36Z
---

# theory/g0_cycles/L15415_multipliers_in_rational_intervals

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15415_multipliers_in_rational_intervals/_proof|_proof]]: Track the multiplier at a cut. A pair of Bernoulli weights
offsets its contribution to the interval length, while
congruences limit the number of starts with the same image.

[[theory/g0_cycles/L15415_multipliers_in_rational_intervals/evidence/_index|evidence/]]: Rational logarithm enclosures for both moving cuts and the
large interval bound. Short signed paths also test the two
congruences and integral separation at a common image.

***

**Counting at an intermediate date allows a longer parity record
than the one needed just to distinguish the starts.**

## Statement

Let $D,X\ge1$, $M=D^2X$, $m=\log_2 M$, and $\eta=10^{-9}$.
On rationals of denominator prime to six, let $T(x)$ be $x/2$
for even reduced numerator and $(3x+1)/2$ for odd reduced
numerator. Set
$$
 J_i=\#\{0\le v<i:T^v x\text{ is odd}\},\qquad
 L_i=3^{J_i}/2^i.
$$
In a real interval of length $X$, let $F(c)$ count reduced
fractions $x$ of denominator $d$ with $D\le d<2D$, $(d,6)=1$,
and
$$
 L_i\ge M^{-\eta}\qquad (0\le i\le\lceil cm\rceil).
$$
The bounds below are uniform in $D,X$ and the interval location.

**(a)** With no further hypotheses,
$$
 F(1.14)\ll M^{0.95},\qquad
 F(2.01)\ll D^{1.5}X^{0.95}\quad(X\ge M^{0.84}).
$$

**(b)** Assume W of [[theory/g0_cycles/L15414_fractions_at_two_moduli/_index|L15414]], the composite
Weil bound for Kloosterman sums. Then
$$
 F(1.14)\ll D^{2\cdot0.9433}X^{0.961},\qquad
 F(1.14)\ll M^{0.9433}\quad(X\le M^{0.4}).
$$

**(c)** Assume H of [[theory/g0_cycles/L15414_fractions_at_two_moduli/_index|L15414]], the scalar
Hecke norm bound for powers of two at the specified ternary levels.
Then
$$
 F(1.31)\ll D^{2\cdot0.93523}X^{0.967},\qquad
 F(1.31)\ll M^{0.93523}X^{0.024}\quad(X\le M^{0.48}).
$$

## What it says

The past fixes a ternary residue at the observation date. The
future fixes a binary one. In (b) and (c) the date depends on
the past odd count. The rule for choosing it makes the loss
from the real interval and the cost of the two residue tests
depend on the same power of the observed multiplier.

## What it does not give

The condition concerns all prefix multipliers, even if two starts
merge. It is not an assertion about every start whose final
image is large. There is no numerical threshold for the implicit
constants.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14504_geometric_gaps_and_continuations/_index|L14504 treats continuation probabilities]]
under specified laws and prefix constraints.
[[theory/g2_divergence/L15072_translated_images_with_two_orders/_index|L15072 counts image and odd-count pairs on translated integer intervals]],
and [[theory/g2_divergence/L15322_translated_images_for_every_offset/_index|L15322 translates one class at a fixed offset]].
Here we count starts across an entire denominator range.
The proof bounds the multiplicity of an image within each
group of words.

**The search behind "new".** On 2026-12-26 the search of
`wiki/lemmas.md`, theory, research, and the library for rational
starts and intervals, two moduli, $D^2X$, odd frequency,
translated images, $0.93523$, and $0.9433$ found the related
results above. No outside priority search was made.

## Standing

Author-recorded, tier 0. An Astra writer supplied the three
arguments in a working text. Other Astra readers challenged
the two choices of the moving date and the large-interval
argument independently of the writer and this card's Astra author.
The author read the full arguments, derived the estimates
including the rounding losses, and checked the numerical
inequalities with rational intervals. No independent verification
record is filed.

**Dependency roles.** The [proof](_proof.md) uses the three
bounds of [[theory/g0_cycles/L15414_fractions_at_two_moduli/_index|L15414 at tier 0]] separately.
Part (a) uses its Fourier estimate only for the large-interval
bound. Part (b) uses its centered second moment under W.
Part (c) uses its projective bound under H. The two conditional
parts share a choice of observation rule. Neither requires the
other analytic hypothesis.

## How to verify

Check the image multiplicity at fixed past length and weight,
then the exponent of the image interval in each of the three
bounds. The [rational enclosures](evidence/_index.md) check the
strict margins over the entire range of interval lengths.

## Roadmap

[[theory/g0_cycles/L15416_cycle_gaps_across_denominators/_index|L15416 converts these finite observations to counts of cycles]]
by charging a multiplier below the floor to a smaller site.
