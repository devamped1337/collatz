---
name: theory/g0_cycles/L15417_periods_and_reduced_odd_frequencies
desc: |
  In any N consecutive labels, all but O(N^0.99998) require
  denominator above N^0.5346 under a Hecke bound, or N^0.53
  under a Weil bound. Labels are least periods or reduced odd
  frequency denominators. An elementary estimate counts entire
  reduced ratios for a smaller denominator cutoff.
tags: []
sources: []
id: L15417
statement: |
  Use the shortcut T(x)=x/2 or (3x+1)/2 by parity of the
  numerator on reduced rationals of odd denominator. Count
  nonzero cycles once, with least period n, odd count k,
  denominator b and c=n/gcd(n,k). Both signs are included.
  (a) For B,H>=2 the number of distinct k/n with c<=H and
  b<=B, over all multiples of the reduced pair, is
  O(1+inf_(0<r<1/4)(Hr+B^2.95 r^(-.85)+B^1.5 r^(-.95))).
  At B=H^.01 it is O(H^(193/390)). For all sufficiently large
  integers m fewer than 2^(.495m) values c<512m 2^m support
  any such cycle with b<=2^(m/100).
  (b) Assume H of L15414, the scalar Hecke norm bound for all
  powers P of two and Q>=3 of three, and set
  (sigma,tau,a)=(.93523,.967,.5346). Alternatively assume W
  of L15414, the composite Weil bound, and set
  (sigma,tau,a)=(.9433,.961,.53). Use L328 for the logarithms.
  In any N>=2 consecutive positive integers, outside a common
  set of O(N^.99998) labels, every cycle with n or c equal to
  a remaining label has b>N^a. For either label l=n,c put
  Y_j(s,B;l)=sum_(cycles with l=j,b<=B) b^(-s).
  For 0<=s<4sigma-2 and 0<alpha<1/(2sigma-s) there exists
  epsilon>0 such that Y_j(s,N^alpha;l)<=N^(-epsilon)
  outside O(N^(1-epsilon)) labels in any such interval.
  For either label the set E of j supporting b<=j^a has
  sum_(j in E) 1/j finite. For every g(v) tending to infinity,
  the positive integers v divisible by some j in E with
  j>=g(v) have natural density zero.
  [map: shortcut T on rationals]
status: proved
tier: 0
depends_on: [L328, L15414, L15416]
created: 2026-12-26T08:11:36Z
updated: 2026-12-26T08:11:36Z
---

# theory/g0_cycles/L15417_periods_and_reduced_odd_frequencies

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15417_periods_and_reduced_odd_frequencies/_proof|_proof]]: Count primitive pairs in an initial strip by including the
origin. A translated strip needs control of a primitive line
direction. Apply the gap counts outside the strip.

[[theory/g0_cycles/L15417_periods_and_reduced_odd_frequencies/evidence/_index|evidence/]]: Test return lengths, least periods, and reduced frequencies,
the lattice estimates for two strips, and the exponents.

***

**Most least periods and most denominators of reduced odd
frequencies force the rational cycle denominator above a power
of the interval length. A separate elementary argument counts
entire reduced frequencies for a smaller cutoff.**

## Statement

Let $T(x)=x/2$ or $(3x+1)/2$ according as the reduced numerator
is even or odd, on rationals of odd denominator. Count each
nonzero cycle $C$ once up to rotation. Let $b$ be its reduced
denominator, $n$ its least period, and $k$ the odd count in
that period. Write
$$
 \frac{k}{n}=\frac{u}{c}\quad\text{in lowest terms},\qquad
 c=n/\gcd(n,k).
$$
Both signs and all odd counts are included.

**(a) Entire reduced frequencies.** For $B,H\ge2$,
$$
 \#\{k/n:c\le H,\ b\le B\}
 \ll 1+\inf_{0<r<1/4}
          (Hr+B^{2.95}r^{-0.85}+B^{1.5}r^{-0.95}).
$$
At $B=H^{0.01}$ this is $O(H^{193/390})$. For all sufficiently
large integers $m$ fewer than $2^{0.495m}$ values
$1\le c<512m\,2^m$ admit any cycle with $b\le2^{m/100}$.
For each reduced $u/c$ the test covers all binary return words
of length $lc$ and weight $lu$, simultaneously for every
positive integer $l$. There is no gap cutoff in the conclusion.

**(b) Translated intervals.** Use either choice of hypothesis
from [[theory/g0_cycles/L15414_fractions_at_two_moduli/_index|L15414]].
$$
 \begin{array}{c|ccc}
 \text{hypothesis}&\sigma&\tau&a\\ \hline
 \text{H, scalar Hecke norm bound}&0.93523&0.967&0.5346\\
 \text{W, composite Weil bound}&0.9433&0.961&0.53
 \end{array}
$$
The first choice uses H for all powers $P$ of two and
$Q\ge3$ of three. In any interval of $N\ge2$ consecutive
positive integers, remove a common set of $O(N^{0.99998})$
integers. Every cycle for which **either** $n$ **or** $c$
is a remaining integer has $b>N^a$.

More generally, for either label $\ell=n$ or $\ell=c$ set
$$
 Y_j(s,B;\ell)=\sum_{\substack{C:\ \ell=j\\b\le B}}b^{-s}.
$$
For $0\le s<4\sigma-2$ and $0<\alpha<1/(2\sigma-s)$
there is an $\epsilon>0$ such that
$$
 Y_j(s,N^\alpha;\ell)\le N^{-\epsilon}
$$
outside $O(N^{1-\epsilon})$ labels in every such interval.
The constants may depend on $s,\alpha$. For either label, let
$E$ consist of all $j$ supporting some cycle with $b\le j^a$.
Then $\sum_{j\in E}1/j<\infty$. For every function $g(v)$
tending to infinity, the integers $v$ divisible by some
$j\in E$ with $j\ge g(v)$ have natural density zero.

## What it says

For almost every positive integer $n$, every primitive binary
word of length $n$ containing a one has rational cycle denominator
above $n^a$ under the chosen hypothesis in (b). A primitive word
is one that is not a proper power. For $\ell=c$ the weighted
sum counts cycles separately over all multiples of the reduced
pair, without a cutoff on $n$. In (a) each reduced pair is
counted just once.

## What it does not give

The exceptional labels can include every least period of a
positive integer cycle. Repeating the word for $1,2$ keeps
denominator one at every even word length. Hence the bound in
(b) must keep its threshold on the underlying label. The estimate
in (a) gives neither an effective starting scale nor prescribed
interval labels of the kind discussed in
[[research/kills_and_linear_floor/open_leads|the crossing proposal in lead 6]].

## What was on file and what is new

[Hong, *How Many Least Periods Can Collatz Cycles Have?*](https://doi.org/10.5281/zenodo.25438707),
in “Small denominators on the critical line”, gives a weighted
interval bound for $0\le s\le1$ for positive cycles of least
period $n$ with $k=\lfloor n\log_3 2\rfloor$. The corresponding
density-one exponent at $s=0$ is $1/(2H_2(\log_3 2))$, with
$H_2$ the binary entropy. The two conditional bounds here
apply to every weight and both signs, with a second label
and a saving by a power in the exceptional count.

[[theory/g0_cycles/L15015_periods_in_short_intervals/_index|L15015 counts pairs and ratios for positive integer cycles]].
[[theory/g0_cycles/L14456_critical_products_and_cancellation/_index|L14456 gives bounds for special products and a moment rate for cancellation]].
The [[research/models_computation/tao_power_rate/exact_cycle_denominators|two-period construction]]
and [[research/models_computation/tao_power_rate/critical_cycle_counts|counts at prescribed critical denominators]]
address the number of cycles at chosen parameters.
[Hong, *Collatz Cycles Cancel at Random*, Section 1](https://doi.org/10.5281/zenodo.25438736)
compares cancellation at fixed length and weight to a random
gcd for frequencies bounded away from zero and one. Here the
question is which labels admit even one cycle below a cutoff.

Part (a) gives an elementary exponent. For a different
approach to counting sites one fractional part at a time,
[[theory/g2_divergence/L15322_translated_images_for_every_offset/_index|L15322(a) translates a residue class]]
and [[theory/g2_divergence/L15072_translated_images_with_two_orders/_index|L15072 counts translated images]]
using the finite-place rational Subspace Theorem and three
integer vector inequalities. No optimality is claimed here.
The classical [[../library/lagarias_1990_rational_cycles/theorem_2_1|return formula of Lagarias]]
is derived in the proof to distinguish return lengths from
least periods.

**The search behind "new".** On 2026-12-26 the search of
`wiki/lemmas.md`, theory, research, and the library covered
least periods, reduced ratios, odd frequencies, rational cycles,
denominator bounds, $512m\,2^m$, $193/390$, $0.52634$, $0.5346$,
and $0.99998$. Hong's two texts on least periods and on
cancellation were also consulted for comparison. No general
literature search or claim of priority is intended.

## Standing

Author-recorded, tier 0. An Astra writer gave the weighted
count and the elementary estimate for reduced pairs.
A separate Astra reader examined the deductions from the cycle
bounds independently of that writer and this card's Astra author.
The author read the full text, derived the strip estimates,
the parameter choices, and the treatment of repetitions, and
read Hong's least-period argument and the cancellation paper's
opening results. No independent verification record is filed.

**Dependency roles.** [[theory/g0_cycles/L15416_cycle_gaps_across_denominators/_index|L15416 at tier 0 supplies both gap counts]].
Part (a) uses only its elementary count. Part (b) takes
the weighted count under the respective input defined by
[[theory/g0_cycles/L15414_fractions_at_two_moduli/_index|L15414]]. For translated intervals
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 at tier 1 gives the exponent $13.3$ for the linear form]]
through Rhin's Proposition as used there. The logarithm
estimate is unnecessary for (a). The source comparisons do
not enter the deductions.

## How to verify

In the [proof](_proof.md) check that passing to the least
period retains an integer multiple of the reduced pair.
For translated intervals check the primitive direction
of a collinear set and the common $\epsilon$ in the two
bounds. The [finite checks](evidence/_index.md) test these
distinctions and the exponent arithmetic.

## Roadmap

Part (a) bounds an exceptional set without prescribing it.
Excluding a particular reduced pair requires further control
within that set.
