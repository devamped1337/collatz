---
name: theory/models_computation/tao_power_rate/L16123_words_in_coprime_powers
desc: |
  In almost every row of a run of coprime powers, each
  prescribed digit word occurs at least m^(1-epsilon) times
  in the lowest m positions. For fixed integer multipliers
  the count holds in every long interior block. Individual
  exceptional powers are allowed.
tags: []
sources:
  - "P. Corvaja and U. Zannier, On the length of the continued fraction for values of quotients of power sums, J. Théor. Nombres Bordeaux 17 (2005), 737–748, rational Subspace Theorem on p. 741"
  - "D. J. Rudolph, ×2 and ×3 invariant measures and entropy, ETDS 10 (1990), 395–406, circle entropy dichotomy on p. 395"
id: L16123
statement: |
  Fix coprime integers A,B>=2, 0<epsilon<1 and a finite
  nonempty list of nonempty base-A digit words. Take m to
  infinity in the integers. Use the lowest m digits of q B^n,
  padded with zeros, read high to low. Count overlapping
  occurrences. Take q a unit in the A-adic integers.
  Assume the rational Subspace Theorem at infinity and
  the primes of AB. For each 1<=p<=m^(1-epsilon) the number
  of n in any run of m consecutive nonnegative exponents
  having fewer than m^(1-epsilon) unequal digit pairs at
  distance p is at most m^(1-epsilon+o(1)), uniformly in
  p, q, and the run.
  Assume also Rudolph's circle dichotomy for A,B, that
  jointly invariant semigroup-ergodic Borel probabilities
  under multiplication by A,B are Lebesgue or have zero
  entropy for each generator. A row fails if some listed
  word occurs fewer than m^(1-epsilon) times. In any such
  run o(m) rows fail, uniformly in q and the run. For each
  fixed 0<alpha<=1 and each sufficiently large fixed integer
  J, at most m^(1-epsilon+o(1)) indices n in the run start
  J consecutive rows with at least alpha J failures, allowing
  the J rows to extend past the run. Finally, for any fixed
  positive integer q and fixed lambda>0, all but o(m) indices
  m<=n<2m have at least m^(1-epsilon) copies of every listed
  word in every interval of at least lambda m digits of the
  ordinary unpadded expansion of q B^n.
  [map: multiplication by B in base A]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16123_words_in_coprime_powers

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16123_words_in_coprime_powers/_proof|_proof]]: Pack digit changes in pairs of rows using the rational
Subspace Theorem. An entropy argument gives a finite
family of rational exceptions to a word test. Clearing
their denominators converts changes into word occurrences.

[[theory/models_computation/tao_power_rate/L16123_words_in_coprime_powers/evidence/_index|evidence/]]: Compare signed digit sums between zeros of a carry, test the
mismatch bound, and recover word positions and open-cylinder
endpoints by modular arithmetic in four bases.

***

**Most powers of two have nearly linearly many copies of
each fixed ternary word even inside each long digit interval.
The same holds for binary words in powers of three.**

## Statement

Fix coprime integers $A,B\ge2$, $0<\epsilon<1$, and a finite
nonempty list of nonempty words on the digits $0,\ldots,A-1$.
Let $m$ tend to infinity through integers. Count occurrences
from high to low, with overlaps. Take $q$ a unit in the
$A$-adic integers, meaning compatible residues modulo all
$A^j$ with $\gcd(q,A)=1$. Row $n$ consists of the lowest
$m$ digits of $qB^n$, with zero padding. Consider any run
of $m$ consecutive nonnegative exponents.

Assume the finite-place rational Subspace Theorem at infinity
and the primes dividing $AB$. For each integer
$1\le p\le m^{1-\epsilon}$, at most $m^{1-\epsilon+o(1)}$
rows of the run have fewer than $m^{1-\epsilon}$ unequal
digit pairs at distance $p$ in the row. The bound is uniform
in $p,q$ and the run. The exceptional set may depend on $p$.

For the remaining conclusions assume also Rudolph's circle
entropy dichotomy for the pair $A,B$ as stated in Section 4
of the [proof](_proof.md).

- A row fails if some listed word has fewer than
  $m^{1-\epsilon}$ copies. Only $o(m)$ rows in a run fail.
- For every fixed $0<\alpha\le1$ and each sufficiently large
  fixed integer $J$, at most $m^{1-\epsilon+o(1)}$ starting
  exponents in the run have at least $\alpha J$ failures
  among the next $J$ rows including the starting row. These
  windows may go beyond the end of the run. Both bounds are
  uniform in $q$ and the run.
- For any fixed positive integer $q$, allowing common factors
  with $A$, and any fixed $\lambda>0$, all but $o(m)$ exponents
  $m\le n<2m$ satisfy the word count simultaneously on every
  interval of at least $\lambda m$ digits of the ordinary
  expansion of $qB^n$ without padding. The required count
  in each such interval for each word is $m^{1-\epsilon}$.

## What it says

One may prescribe a finite collection of patterns before
choosing the exponent interval. In particular the result
applies to the binary and ternary multipliers that occur
when comparing different numbers of odd and even steps.
The interior estimate allows the digit interval to depend
on the exponent.

## What it does not give

There is no positive frequency conclusion for any one word,
no effective threshold, and no exclusion of arbitrarily
large exceptional individual powers. The estimates concern
powers. A sum of powers with signs or shifts can have
different digits.

## What was on file and what is new

The [[theory/models_computation/tao_power_rate/L15407_affine_distance_from_rational_digits/digit_packing|local packing in L15407]]
uses centered digits for an affine distance. L15785 estimates
separation over finite times. The
[[theory/models_computation/L15425_digit_packing/_index|digit-change bound of L15425]]
already controls few changes at the low end under its
quantitative input. Here a fixed-dimensional argument suffices
and applies around an interior mark. The circle step turns
changes for a fixed multiple into many occurrences of an
arbitrary word. It controls how often a whole exponent
window can contain a specified proportion of failures.

**The search behind "new".** The internal comparison covered
the ledger, theory, research pages, and library cards for
coprime powers, digit changes, prescribed words, and ternary
digits of powers of two. No outside priority is claimed.

## Standing

Proved at tier 0. A GPT-6 research writer supplied the
typical-row statements, an argument from triangular regions,
and the circle construction. A separate GPT-6 reader examined
the earlier triangle estimate. The GPT-6 card author replaced
that estimate by a derivation from signed digit differences
and packing, obtained the displayed local exponent, and
rederived the circle and interior arguments. The earlier
reading does not cover this proof. No independent verification
record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
This focused reading confers no tier.

**Dependency roles.** The
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|rational Subspace Theorem on printed page 741 of Corvaja and Zannier]]
excludes sparse short lists and extended constant intervals
in the interior. The library records claims checked. For the
word conclusions we use the
[[../library/rudolph_1990_x2_x3_invariant_measures/theorem_4_9|circle dichotomy distinguished from Rudolph's lifted Theorem 4.9]].
The library records claims checked for the fixed pair two
and three. The card author read the general coprime-pair
formulation on printed page 395 and the probability convention
on page 399. The two published results are assumed. The other
cards are comparisons and sources of method.

## How to verify

Check the two bases of forms in Section 1 of the [proof](_proof.md),
then the end gaps in a trimmed comparison, the constant in
(4) independent of subdivision, and the support in the middle
of each eligible digit block. Check both limiting operations
in Section 4 before using the compact cover in Section 5.
Run the [finite checks](evidence/_index.md) for carries and
digit positions.

## Roadmap

A power bound on the total count of failing rows would require
more control than the fixed-length window estimates give here.
