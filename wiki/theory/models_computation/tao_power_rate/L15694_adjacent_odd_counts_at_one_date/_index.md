---
name: theory/models_computation/tao_power_rate/L15694_adjacent_odd_counts_at_one_date
desc: |
  Subtract two harmonic sums at adjacent odd counts and the
  same shortcut date. Opposite signs on two ranges of final
  sites measure escape and additional cycles. Repeated visits
  stay in both sums.
tags: []
sources:
  - "P. Corvaja and U. Zannier, On the length of the continued fraction for values of quotients of power sums, J. Théor. Nombres Bordeaux 17 (2005), 737–748, finite-place rational Subspace Theorem on p. 741"
id: L15694
statement: |
  Use T(2u)=u, T(2u+1)=3u+2 on positive integers. Let J_n
  count odd departures before shortcut date n. Set
  j=floor((n+sqrt(n))/2), H_n(k,y)=sum_(T^n x=y,J_n(x)=k) 1/x,
  D_n(y)=n(H_n(j-1,y)-H_n(j,y)), C=ln(4/3)sqrt(2/pi)exp(-1/2)/2.
  Components E under meeting at possibly different times
  have natural densities d_E. Write p_E for least cycle period,
  q_E for odd count per period and P(y)=C d_E/(q_E-p_E/2)
  on the sites of cycles other than {1,2}, zero elsewhere.
  Put v_+=max(v,0) and use zero for an empty supremum.
  As positive integers n tend to infinity let integers B=B_n
  tend to infinity with B=o(sqrt n).
  (a) The maximum of D_n(y)_+ on B<y<=(3B+1)/2 tends to
  2C sup_(escaping E) d_E. The maximum of (-D_n(y))_+/sqrt n
  on 3<=y<=B tends to sup_(y>=3) P(y). Each upper cutoff may
  be removed using a supremum. Every start reaches one iff
  the larger of the two finite maxima has zero lower limit.
  (b) D_n(y)/sqrt n + P(y) tends to zero uniformly on y>=3
  and in sum of absolute values on 3<=y<=B.
  (c) Assuming the finite-place rational Subspace Theorem and
  the three integer vector bounds of L14098, (a) and (b)
  also hold for B tending to infinity with B^.906311=O(sqrt n).
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14098, L14130]
created: 2026-12-27T09:59:25Z
updated: 2026-12-27T09:59:25Z
---

# theory/models_computation/tao_power_rate/L15694_adjacent_odd_counts_at_one_date

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15694_adjacent_odd_counts_at_one_date/_proof|_proof]]: Differentiate the binomial approximation at the count level.
Sum that derivative along a repeated visit before taking
its positive part. The opposite sign survives on a cycle.

[[theory/models_computation/tao_power_rate/L15694_adjacent_odd_counts_at_one_date/evidence/_index|evidence/]]: Compare direct and inverse sums at both counts and reconstruct
the full cut. Check the opposite signs of a single term and
a lap sum using exact binomial weights.

***

**Two odd counts at one date distinguish the two ways to
miss one.** At a large site a positive peak measures the
largest escaping component. At a site on an additional cycle
the opposite sign persists on a larger scale. Neither test
requires recognizing a first visit or a cycle.

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers. Let
$J_n(x)$ count the odd sites $T^i x$ for $0\le i<n$. Put
$$
 \begin{aligned}
 j&=\lfloor(n+\sqrt n)/2\rfloor,
 & H_n(k,y)&=\sum_{\substack{x\ge1,\ T^n x=y\\ J_n(x)=k}}\frac1x,\\
 C&=\tfrac12\ln(4/3)\sqrt{2/\pi}\exp(-1/2),
 &D_n(y)&=n\big(H_n(j-1,y)-H_n(j,y)\big).
 \end{aligned}
$$
The sums are finite since $3^k x\le 2^n y$. Earlier visits
to $y$ are allowed.

Group starts into components $E$ by eventual meeting, allowing
unequal meeting times. Write $d_E$ for their natural densities.
An escaping component leaves every finite set. Every other
component has a cycle. For a cycle other than $\{1,2\}$ let
$p_E$ be its least shortcut period and $q_E$ its odd count
in one period. Define
$$
 P(y)=
 \begin{cases}
 C d_E/(q_E-p_E/2)& y\text{ lies on such a cycle in }E,\\
 0&\text{otherwise}.
 \end{cases}
$$
In particular $P$ vanishes on the paths leading up to a cycle.
Write $v_+=\max(v,0)$ and take an empty supremum to be zero.

Let the positive integer $n$ tend to infinity and let
$B=B_n$ be integers tending to infinity with $B=o(\sqrt n)$.

**(a) Two maxima.** We have
$$
 \begin{aligned}
 \max_{B<y\le(3B+1)/2}(D_n(y))_+
     &\longrightarrow 2C\sup_{E\ \mathrm{escaping}}d_E,\\
 \max_{3\le y\le B}\frac{(-D_n(y))_+}{\sqrt n}
     &\longrightarrow \sup_{y\ge3}P(y).
 \end{aligned}                                                    \tag{1}
$$
One may remove either upper cutoff and take a supremum.
Every start reaches one if and only if the larger of the
two finite maxima has lower limit zero.

**(b) The cycle masses.** The second limit holds site by
site with the stronger estimates
$$
 \sup_{y\ge3}\left|D_n(y)/\sqrt n+P(y)\right|\to0,\qquad
 \sum_{3\le y\le B}\left|D_n(y)/\sqrt n+P(y)\right|\to0.           \tag{2}
$$

**(c) Larger cutoffs.** Assume the finite-place rational
Subspace Theorem and the three integer vector bounds of
L14098. Both (1) and (2), including the variants in (a), hold
also for $B\to\infty$ with $B^{0.906311}=O(\sqrt n)$.
For instance take $B=\lfloor n^{0.55}\rfloor$.

## What was on file and what is new

[[theory/g2_divergence/L14029_polynomial_peaks_after_a_low_visit/_index|L14029]]
recovers component maxima after a low visit, an exit or
repeat test and a choice of recording date.
[[theory/models_computation/tao_power_rate/L14146_local_predecessor_counts_at_a_fixed_target/_index|L14146]]
counts all arrivals at a fixed target with unit weights.
Here we keep all arrivals with reciprocal weights and take
the difference at each final integer, even a moving one.

[[theory/g2_divergence/L14039_signed_sources_and_odd_count_jumps/_index|L14039]]
differences odd counts after weighting by terminal parity and
summing over sites.
[[theory/models_computation/tao_power_rate/L14363_splitting_the_signed_balanced_row/_index|L14363]]
uses the last two departures on one balanced count.
[[theory/models_computation/tao_power_rate/L15482_positive_changes_on_a_delayed_path/_index|L15482]]
differences shortcut dates after summing over odd counts.
In (1) the date and endpoint stay fixed in the subtraction.
The two normalizations arise because repeated visits add a
signed sum over laps.

## What it does not give

Neither upper bound needed for vanishing follows. The cycle
maximum measures density divided by excess odd count per lap.
The uniform estimate in (2) does not assert convergence in
sum norm over all sites.

## Standing

Proved at tier 0, recorded by Plasma AI. The working notes
*Adjacent balanced counts without a stopping condition* and
*Both failures from two adjacent counts at one date* supply
the argument. Two GPT-6.3 Astra readers independent of the
writers and the card author checked the two finite maxima at
$B=o(\sqrt n)$, including the signed approximation and lap
sum. One pointed out the need to separate multiples of three
from sites failing the tilt. The card author derived the
argument here, including the uniform and summed errors, both
uncapped versions and the larger range from the strict saving
in L14098. The source readings do not certify those extensions
or this text. No independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]
gives the head law at tilt $1/16$, its positive masses
and the densities of invariant sets. Section 1 uses
the offset measure, summable errors and strict size law in
`paper/parts/p04_backward_tree/first_arrivals_uniform.tex`
(`strict_bands_measure`, `strict_bands_variation` and
`strict_size_law`).
Only (c) uses
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_index|L14098, sparse visits]],
with the zero correction schedule on simple paths. It carries
the three vector bounds and the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
at infinity, two and three through the separation argument.
The library holds the statement checked and imports the
theorem. The card author read these inputs at the indicated
scope and uses them without rederivation, with both claims
at tier 0.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15694_adjacent_odd_counts_at_one_date/_proof|proof]]
check the sign of the half-step derivative and the integral
from any starting point of the lap sum. In the last section
distinguish the two uses of the entropy bound.
The [[theory/models_computation/tao_power_rate/L15694_adjacent_odd_counts_at_one_date/evidence/_index|finite checks]]
compare direct counts, inverse words and the tilted cut.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15694_adjacent_odd_counts_at_one_date/evidence/main.py
~~~

## Roadmap

Can one bound the positive peak on a growing interval by
$o(1)$ along a subsequence? The corresponding question for
the negative peak uses the larger scale $\sqrt n$.
