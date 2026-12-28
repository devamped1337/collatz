---
name: theory/g0_cycles/L15611_edit_costs_at_typical_periods
desc: |
  Allowing the edit scale to vary realizes each fixed target at least
  eight times the baseline rate at almost every eligible period. The
  sharp resolution threshold concerns only the prescribed canonical
  family.
tags: []
sources:
  - "K. Ford, The distribution of integers with a divisor in a given interval, Corollary 2"
id: L15611
statement: |
  For shortcut T on rationals of odd denominator, count cycles of
  either sign up to rotation, of least period n. The branches for even
  and odd reduced numerator are x/2 and (3x+1)/2. Fix a mixed binary
  word B with primitive root U of length l and fraction h of ones. Let
  b be the reduced positive denominator, d the minimum number of
  single-letter insertions, deletions and substitutions from a
  rotation of the departure word to B^j for j>=0. Use natural logs,
  beta=max(ln 2,h ln 3), C=d ln(b)/n. For m uniform among the positive
  integers at most X, take positive parameters H,W0 with ln H / ln ln
  ln X tending to infinity, H <= ln X/(4 ln ln ln X), W0 tending to
  infinity and ln W0=o(ln H). Put xi=ln 3-1. Set n=lm, fix t>=8 beta
  and put nu=2 at equality and 1 otherwise. For 0<s<nu xi the window
  H/W0<=ln d<=H, |C-t|<=H^(-s) contains at least m^(1-o(1)) cycles
  with probability tending to one. If gcd(l,lh)=1 the proportion of
  lengths up to X supporting this window tends to 1/l. For each
  coprime u>v>1 with uv dividing m and both logarithms in [H/W0,H],
  let g=m/(uv). In U^m swap a fixed internal unequal adjacent pair in
  copies indexed 0 mod gv or floor(g/2) mod gu, starting from zero.
  For these placements the count satisfying just the cost inequality
  is H^(xi-s/nu+o(1)) with probability tending to one for 0<s<nu xi,
  and zero with probability tending to one for s>nu xi. For any fixed
  A>0 and D tending to infinity with D<=sqrt(X), only o(X) lengths
  n<=X admit d<=AD and ln b<=AX/D. Assume Dusart Theorem 6.10 and
  Ford-Green-Koukoulopoulos Lemma 2.2 as in L15610. For the two length
  assertions assume the inputs of L15512, L15561 and Ford Corollary 2
  on divisors in an interval.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L15610, L15512, L15561]
created: 2026-12-26T19:34:30Z
updated: 2026-12-26T23:10:20Z
---

# theory/g0_cycles/L15611_edit_costs_at_typical_periods

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15611_edit_costs_at_typical_periods/_proof|_proof]]: Use two disjoint periodic schedules to realize a specified cost. A
prescribed distance scale would require a divisor in a fixed
multiplicative interval.

[[theory/g0_cycles/L15611_edit_costs_at_typical_periods/evidence/_index|evidence/]]: Check two transposition schedules for coprime pairs and a range of
offsets.

***

**Allowing the edit scale to vary realizes each fixed target at
least eight times the baseline rate at almost every eligible
period.**

## Statement

Use natural logarithms and the shortcut map on rationals of odd
denominator. The map sends $x$ to $x/2$ for even reduced numerator
and to $(3x+1)/2$ for odd reduced numerator. Count cycles of either
sign up to rotation by least period $n$. The primitive binary
departure word $W$ records the parities. The reduced positive
denominator $b$ is constant on each cycle.

Fix a binary word $B$ containing both symbols. Its primitive root
$U$ has length $l$ and fraction $h$ of ones. Let $d$ be the minimum
number of single-letter insertions, deletions and substitutions
taking a rotation of $W$ to a power of $B$, allowing the empty
power. Write
$$
\beta=\max(\log 2,h\log3),\qquad C=d\log b/n.
$$

Choose $m$ uniformly from the positive integers at most $X$. Use
natural logarithms. Set $\xi=\log3-1$ and let the positive
parameters $H,W_0$ satisfy
$$
\frac{\log H}{\log\log\log X}\longrightarrow\infty,\quad
H\le\frac{\log X}{4\log\log\log X},\quad
W_0\to\infty,\quad \log W_0=o(\log H).
$$
An exponent with $o(1)$ in a probability statement means that each
estimate with fixed positive exponent slack holds with probability
tending to one.

Put $n=lm$. Fix $t\ge8\beta$ and let $\nu=2$ at equality and $\nu=1$
otherwise. For fixed $0<s<\nu\xi$, with probability tending to one
there are at least $m^{1-o(1)}$ cycles satisfying
$$
 H/W_0\le\log d\le H,\qquad |C-t|\le H^{-s}.
$$
If $\gcd(l,lh)=1$, the fraction of all lengths up to $X$ supporting
this window tends to $1/l$.

For the canonical family take coprime $u>v>1$ with $uv\mid m$ and
$H/W_0\le\log u,\log v\le H$. Set $g=m/(uv)$. In $U^m$ swap the same
fixed internal unequal adjacent pair in every copy indexed by
$0\bmod gv$ or $\lfloor g/2\rfloor\bmod gu$, starting at zero. We
can restrict to $g\ge3$ since this holds simultaneously with
probability tending to one. In this family the number satisfying the
cost inequality alone is $H^{\xi-s/\nu+o(1)}$ with probability
tending to one for $0<s<\nu\xi$. For fixed $s>\nu\xi$ that number is
zero with probability tending to one.

In contrast, for fixed $A>0$ and $D=D(X)\to\infty$ with
$D\le\sqrt X$, only $o(X)$ lengths $n\le X$ admit $d\le AD$ and
$\log b\le AX/D$.

## What it says

The two schedules have limiting cost $2\beta(2+e^z+e^{-z})$ at
logarithmic ratio $z$. The minimum is quadratic, which doubles the
resolution exponent there. Varying one offset supplies many cycles
from a single pair.

## What it does not give

The finer exclusion applies only to the canonical placements. The
argument makes no claim that the first target is the smallest
possible cost.

## What was on file and what is new

[[theory/g0_cycles/L15561_lengths_from_comparable_divisors/_index|L15561]]
gives a length criterion up to a fixed multiplier.
[[theory/g0_cycles/L15562_counting_lengths_of_sparse_mixed_words/_index|L15562]]
counts lengths near the square root scale. Here the schedules fit
the original length and approximate a specified cost. The second
length assertion treats the full range of predetermined scales up to
the square root.

The corpus search on 2026-12-26 covered the lemma ledger, theory,
research and library. Search terms included sparse edits, cycle
multiplicities, denominator cost, divisor ratios and signed sums.
This comparison makes no claim of priority outside the corpus.

## Standing

Author-recorded at tier 0. The Astra author adapted the proof from
the working paper. A separate Astra reader checked the argument in
the paper and its use of prior claims. This was a reading of the
argument, without an independent proof of all inputs. No
verification record is filed.

**Dependency roles.**
[[theory/g0_cycles/L15610_coprime_divisors_at_a_prescribed_ratio/_index|L15610]]
counts the factor pairs used for the two schedules.
[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/_index|L15512]]
forces balance in the converse for the proportion of lengths.
[[theory/g0_cycles/L15561_lengths_from_comparable_divisors/_index|L15561]]
supplies a comparable divisor at the given length for the
predetermined scale.

For the divisor pairs use
[[../library/dusart_2010_estimates_some_functions_over_primes_without_r_h/theorem_6_10|Dusart’s Theorem 6.10 on prime reciprocals]]
and
[[../library/ford_green_koukoulopoulos_2023_equal_sums_in_random_sets/lemma_2_2|Lemma 2.2 of Ford, Green, and Koukoulopoulos]]
in the ranges given in
[[theory/g0_cycles/L15610_coprime_divisors_at_a_prescribed_ratio/_index|L15610]].
The estimates are inputs. This use does not verify their proofs. The
two length conclusions also use the sparse inputs recorded in the
two cited cycle claims. Only the predetermined scale uses
[[../library/ford_2008_distribution_integers_divisor_given_interval/corollary_2|Ford’s Corollary 2 on divisors in an interval]].

## How to verify

Read
[[theory/g0_cycles/L15611_edit_costs_at_typical_periods/_proof|the proof]].
Check that rotation cannot identify two different triples and
distinguish the canonical cost tolerance from the two simultaneous
window conditions. See the
[[theory/g0_cycles/L15611_edit_costs_at_typical_periods/evidence/_index|finite checks]]
for the command and coverage.

## Roadmap

More positions in each block give the
[[theory/g0_cycles/L15612_counts_in_three_edit_cost_intervals/_index|counts on three cost intervals]].
