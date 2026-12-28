---
name: theory/g0_cycles/L16121_short_windows_on_odd_paths
desc: |
  Odd windows almost contained in a band of ratio 16/3
  have a common set of first visits of size O(V^0.497).
  The lower edge can vary up to V. This bounds periods
  at that spread. Finiteness needs a separate irrationality
  exponent hypothesis.
tags: []
sources:
  - "P. Corvaja and U. Zannier, On the length of the continued fraction for values of quotients of power sums, J. Théor. Nombres Bordeaux 17 (2005), 737–748, rational Subspace Theorem on p. 741"
id: L16121
statement: |
  Assume the finite-place rational Subspace Theorem at
  infinity, two, and three. On positive odd integers use
  S(x)=(3x+1)/2^g(x), g(x)=v_2(3x+1). For V tending to
  infinity put L=ceil(1.51 log_3 V), D=floor(L/4000).
  For any L consecutive sites and any 0<X<=V with at most
  D sites outside [X,16X/3], the first site inside belongs
  to one common set of O(V^0.497) integers depending only on V.
  In any path of distinct sites, at most O(V^0.497 log V)
  length-L windows admit such an X, also counting circular
  windows once per start on a least cycle of length at least L.
  For a cycle of least period K, minimum z, and mean of g
  in lowest terms a/q, if the maximum is <=16z/3 then
  K << z^0.497 and 0<a/q-log_2 3 << q^(-1000/497).
  Hence if the irrationality exponent of log_2 3 is below
  1000/497, only finitely many such cycles exist.
  At any spread, for V=q^2.01 and q sufficiently large,
  at most O(q^0.999) dates in any q consecutive dates start
  a window admitting such an X. All implied constants
  are absolute. [map: odd Syracuse]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g0_cycles/L16121_short_windows_on_odd_paths

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L16121_short_windows_on_odd_paths/_proof|_proof]]: Encode all band positions at once, compute a third moment of
integer differences on two short words, and separate partial
phase sums by a fixed-dimensional Subspace Theorem.

[[theory/g0_cycles/L16121_short_windows_on_odd_paths/evidence/_index|evidence/]]: Rebuild the two transfers by congruence classes of the
differences. Verify a common positive column on 25 states
and the strict numerical inequalities for the window count.

***

**A single sparse set meets the beginning of every odd
window that spends almost all its time in some allowed band.**

## Statement

Let $S(x)=(3x+1)/2^{g(x)}$ with $g(x)=v_2(3x+1)$ on
positive odd integers. Assume the finite-place rational
Subspace Theorem at infinity, two, and three.

For large real $V$ put $L=\lceil1.51\log_3 V\rceil$ and
$D=\lfloor L/4000\rfloor$. Say a window of $L$ consecutive
sites qualifies at $X$ if $0<X\le V$ and at most $D$ sites
lie outside $[X,16X/3]$. There is a set of $O(V^{0.497})$
odd integers containing the first inside site for every
such window and every qualifying $X$. In particular that site
is among the first $D+1$. On any path with distinct sites,
the number of length-$L$ windows qualifying at some $X$ is
$O(V^{0.497}\log V)$. This also holds for windows taken
cyclically, once per starting site of a cycle of least
period at least $L$.

On a cycle let $K$ be the least period, $z$ the minimum, and
$a/q$ the mean of $g$ in lowest terms. At every spread, for
$V=q^{2.01}$ and sufficiently large $q$, in any $q$ consecutive
starting dates at most $O(q^{0.999})$ start windows qualifying
at some allowed $X$. All constants are absolute.
If the maximum is at most $16z/3$, then
$$
 K\ll z^{0.497},\qquad
 0<a/q-\log_2 3\ll q^{-1000/497}.
$$
Thus only finitely many cycles have this spread if the
irrationality exponent of $\log_2 3$ is less than $1000/497$.
Here the exponent is the supremum of powers $s$ for which
the error is below $q^{-s}$ for infinitely many reduced
rational approximations.

## What it says

The lower edge may change with the window. The exception count
per window includes both high and low excursions. The first
visit estimate does not require distinctness. Distinctness
converts it into a count of starting dates even for overlapping
windows.

## What it does not give

The size threshold is ineffective. The irrationality exponent
condition would hold at exponent two. We do not establish
that condition, exclude all cycles in the band, or control
windows with an arbitrarily large lower edge at fixed $V$.

## What was on file and what is new

[[theory/g2_divergence/L13504_wide_band_endpoint_count/_index|L13504]]
counts endpoints for a system of separated bands of ratio five
or eight with restrictions on steps and heights. Here the
first inside site is counted over a continuum of single bands
of ratio $16/3$ at once. The two-list method of
[[theory/g0_cycles/L13712_coupled_ternary_binary_cycle_counts_and_all_alphabet_spread_bounds/_index|L13712]]
uses phase separation. The additional estimate here counts
three pairs with the same integer difference on two rotation
words. [[theory/g0_cycles/L15439_odd_cycle_stays_up_to_four/_index|L15439]]
controls stays at smaller spread using a logarithm estimate.

**The search behind "new".** The internal comparison covered
the ledger, theory, research pages, and library cards for
odd bands, repeated differences, $16/3$, and odd spread.
No outside priority is claimed.

## Standing

Proved at tier 0. The window and reduced-period statements,
coding argument, and positive column come from a GPT-6 research
writer's working argument. A separate GPT-6 reader examined
the source through the proof of the window count and the
conditional implication. The GPT-6 card author reconstructed
the proof, derived the period and approximation bounds by
counting the first sites on a lap, and implemented the finite
check from the transfer rule. No independent verification
record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
This focused reading confers no tier.

**Dependency roles.** The
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|rational Subspace Theorem on printed page 741 of Corvaja and Zannier]]
places the short phase relations in finitely many subspaces,
with the number of pieces fixed. The library records claims
checked. Its proof is assumed. The additional hypothesis
for finiteness is explicit above. The comparisons supply no
premises.

## How to verify

In the [proof](_proof.md) check the coding of visits outside
the band, the sign of both carries, the divisibility exclusions
after separation, and injectivity on each group of pieces.
Run the [integer certificate](evidence/_index.md) in full.

## Roadmap

The period comparison would exclude large cycles at this
spread given the stated approximation exponent. It leaves
open how to remove that condition.
