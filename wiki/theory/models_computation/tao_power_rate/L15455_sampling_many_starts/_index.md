---
name: theory/models_computation/tao_power_rate/L15455_sampling_many_starts
desc: |
  At any fixed number of prescribed shifts, draw independent
  labels on blocks of eventual counted agreement. The blocks
  also become independent of a short leading prefix. Finite
  experiments approximate their joint law.
tags: []
sources: []
id: L15455
statement: |
  Use T(2n)=n, T(2n+1)=3n+2 and odd counts J_t. Fix finite
  F, label by first hit including date zero or by meeting
  component on a miss. Optionally read (time,count) to a
  hit or relative to a component reference on a miss in
  fixed finite quotients per base label killing any cycle
  vector for component readings. Let mu be the base density
  law with a uniform reading. For fixed k, compact positive
  interval I of positive length and B>0, take x uniform
  on the integers of XI, any integer shifts 0<=h_i<=BX.
  Partition x+h_i by eventual simultaneous agreement of
  sites and counts. Jointly with this partition and the
  index of the cell of x/X among 2^j equal cells of I,
  j=o(b), b=log_2 X, the labels have o(1) total variation
  error against the independent cell and partition marginals
  followed by independent mu draws per block, uniformly.
  Gaps >=aX for fixed a>0 forbid a shared block up to o(1).
  For z uniform on I the same holds on floor(2^b 3^d_i
  (z+c_i)), 0<=c_i<=B, max |d_i|=o(b^.61), adding integer
  d_i to counts and readings, using the cell of z. Shift
  gaps >=a or absolute exponent gaps divided by sqrt b
  tending to infinity forbid sharing up to o(1).
  The integer partition law admits a finite block comparison
  in the iterated limit of simulation. For H=log_2(X/(1+
  diam h)) tending to infinity its cutoff may be H/4.
  For H/sqrt b tending to infinity the partition by equality
  of (T^M(u+h_i),J_M(u+h_i)), M=floor(b/(1-log_2(3)/2)),
  u uniform mod 2^M, has o(1) variation error.
  For x uniform through X the residue posterior at any
  modulus admits an empirical mu coupling at the actual
  class size with expected variation error o(1), with
  joint limits for nested radix classes and fixed sizes.
  At bounded clock orders the conditional entropy equals
  expected empirical entropy up to o(1), also on XI.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13814]
created: 2026-12-26T08:42:41Z
updated: 2026-12-27T04:55:18Z
---

# theory/models_computation/tao_power_rate/L15455_sampling_many_starts

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/_proof|_proof]]: Separate groups of exponents by comparing two or more
count experiments. Transfer back to dyadic cells of the
initial interval to induct on the number of rows.

[[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/covariance|covariance]]: Bound the covariance of smooth terminal count tests in
two groups with well separated initial exponents. The
estimate is uniform over their displacements.

[[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/deadline|deadline]]: Separate the terminal partitions of groups using a single
fair word by estimating conditional covariances on intervals
of geometrically decreasing remaining duration.

[[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/evidence/_index|evidence/]]: Exact comparisons of sublists, translations and integer
lifts for small common blocks, and reversal of a rational
shift before the full date.

[[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/means|means]]: Establish one-row phase means, average separated products
over the entry height, and reduce general shifts to fixed
limiting shifts.

[[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/ranks|ranks]]: Compare two projection norms on one deterministic schedule.
Continue unmarked means after early stops so all unsummed
errors are charged to exits.

[[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/residues|residues]]: An empirical law for a residue class of any size, its
entropy for base labels and joint limits for several
classes of one random integer.

[[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/simulation|simulation]]: Compute the partition weights by finite fair blocks and
independent continuations. A single fair deadline suffices
if the logarithmic separation from full scale dominates
the square root of the log height.

[[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/spectral|spectral]]: A logarithmic bound for the low Fourier frequencies of any
event in a fixed tuple of odd counts, relative to its mass
above a chosen logarithmic floor.

[[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/transfer|transfer]]: Transfer a real integral across a block of fair bits. Only
the gaps inside each list enter the relative error. Their
occupation times allow the errors to be summed.

***

**For every fixed number of translates, the partition by
eventual counted meetings determines how to sample all
their labels up to vanishing total variation error.**

## Statement

Use $T(2n)=n$, $T(2n+1)=3n+2$ on positive integers and
$J_t(x)=\sum_{s<t}(T^s x\bmod 2)$. Fix a finite set $F$
of positive integers, possibly empty. The base label
records the first site in $F$ hit, including date zero.
On a miss it records the meeting component, where paths
may meet at different dates.

A label may also record a clock in a fixed finite quotient
of $\mathbb Z^2$, possibly different for each base label.
For a hit record $(t,J_t)$ through that hit. On a miss
fix a reference in the component and record the clock
vector to a common site minus the reference's vector to
that site. On a component with a cycle require that
the quotient kill the vector of its period and odd
count in one period. Thus the reading is independent
of the choice of common site and visits, since the only
ambiguity after paths join is a multiple of that vector.
Write $\Lambda$ for the resulting label and $\mu$ for
the natural law of the base label followed by a uniform
reading in its group. This is also the natural law of
$\Lambda$.

Fix a positive integer $k$, $B>0$ and a nondegenerate
compact interval $I\subset(0,\infty)$. Sample $x$ uniformly
on the integers of $XI$, allowing either endpoint convention.
Take any prescribed integers $0\le h_i\le BX$, repetitions
allowed. Let $\mathcal P_X$ put $i,l$ together if at some
common date $t$
$$
 (T^t(x+h_i),J_t(x+h_i))=(T^t(x+h_l),J_t(x+h_l)).
$$
Let $C_j$ be the cell index of $x/X$ in the partition
of $I$ into $2^j$ equal subintervals, with ties settled
consistently. For a partition $P$ let $K_P$ draw an
independent label from $\mu$ for each block and copy
it to every index in the block. For $b=\log_2X$ and
$0\le j=o(b)$,
$$
 \left\|\mathcal L(C_j,\mathcal P_X,(\Lambda(x+h_i))_i)
 -\mathcal L(C_j)\otimes
   \sum_P\Pr(\mathcal P_X=P)\,\delta_P\otimes K_P
 \right\|_{\rm TV}=o(1).                                  \tag{1}
$$
The error is uniform over the shifts. Pairs with
$|h_i-h_l|\ge aX$ for fixed $a>0$ share a block with
probability $o(1)$. Thus mutually separated translates
have independent limiting labels. The conclusion also
holds after applying any fixed functions of the labels,
including marks constant on $x\mapsto Tx$ outside $F$.
Indeed on a miss such marks agree at any common site
of two avoiding paths.

More generally use $z$ uniform on $I$ and the sites
$\lfloor2^b3^{d_i}(z+c_i)\rfloor$ for real $b\to\infty$,
$0\le c_i\le B$ and integers $\max_i|d_i|=o(b^{.61})$.
Use the cell of $z$, add $d_i$ to the initial odd count
and $(0,d_i)$ to the clock reading. Then (1) holds with
this adjusted partition and labels. Pairs cannot share
a block except with probability $o(1)$ when their shift
difference stays bounded away from zero **or**
$|d_i-d_l|/\sqrt b\to\infty$. In the latter case no
separation of the shifts is required.

## Computing the weights

For the integer sample the
[[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/simulation|finite block experiment]] gives laws
$\nu_{X,W}$ for which the upper limit as $X\to\infty$ of
the supremum over the shifts of
$\|\nu_{X,W}-\mathcal L(\mathcal P_X)\|_{\rm TV}$ tends
to zero as $W\to\infty$. With
$$
 H=\log_2\frac{X}{1+\max_i h_i-\min_i h_i},
$$
if $H\to\infty$ one can take $W=H/4$. If also
$H/\sqrt b\to\infty$, take just one uniform word $u$
modulo $2^M$ with $M=\lfloor b/(1-\frac12\log_2 3)\rfloor$.
The partition by equality of $(T^M(u+h_i),J_M(u+h_i))$
has variation distance $o(1)$ from the actual partition
law. Any integral lift gives the same partition.

## Conditional distributions from residues

For $x$ uniform through integer $X$, write $\Pi$ for
the conditional label distribution given $x\bmod Q$
and $M$ for the size of that class. Let $Z_1,Z_2,\ldots$
be independent $\mu$ draws, with empirical laws
$\widehat\mu_m$ on their first $m$ entries. Uniformly in
the positive integer modulus, couple
$(M,\Lambda(x),\Pi)$ with $(M,Z_1,\widehat\mu_M)$,
using the exact size law independently of the draws.
The mismatch probability on the first two entries plus
the expected total variation distance on the third tends
to zero. For bounded $X/Q$ the entire triples approach
one another in total variation.

For fixed radix $d\ge2$, $X=d^R$, the posterior path
for moduli $d^{R-l}$, $0\le l\le R$, extended constantly,
converges in law in supremum variation distance to
$(\widehat\mu_{d^l})_{l\ge0}$ from **one** draw sequence.
For any fixed finite collection of sizes $m$ at arbitrary
$X$, moduli $\lfloor X/m\rfloor$ give the joint limit
in total variation of the empirical laws on the sets
$\{j/m:0\le j<m\}\subset\mathbb Q/\mathbb Z$, with
independent $\mu$ draws per distinct point and the draw
at zero as the observed label. See the
[[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/residues|residue argument]] for these limits.
For uniformly bounded clock orders including base labels
alone, the conditional entropy given the residue equals
the expected empirical entropy at size $M$ up to $o(1)$
uniformly in $Q$, also on scaled intervals $XI$.

## What it says

The common low bits can synchronize several paths.
Once the partition is sampled, the remaining label
draws have a simple asymptotic description. No limiting
partition weights need exist along the given shifts.
The proof uses a logarithmic
[[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/spectral|relative Fourier estimate]] for events
in a tuple of counts and sums errors by the increase of
expected absolute count gaps on an appropriate scale.

On translated ternary grids with no delays,
[[theory/models_computation/tao_power_rate/L15795_joint_predictions_at_ternary_dates/_index|L15795(a)]]
assigns one first integer per fair block for a fixed
list. Under the finite-place rational Subspace Theorem
it predicts the results of boundedly many polynomial
tests of bounded degree on the arrival dates.

## What it does not give

The comparison is additive. It does not give conditional
laws on individual partitions of vanishing probability
or a bound uniform in growing $k$. The single-word proof
does not cover bounded $H/\sqrt b$. It does not prove the
power savings in the earlier Fourier estimates, a
varying-function cube bound, or that every site hits one.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14122_fixed_lists_of_prescribed_shifts/_index|L14122]]
gives the separated-list result and residue entropy for
components under arithmetic, smoothing and varying-function
hypotheses. The two- and three-site laws
[[theory/models_computation/tao_power_rate/L14137_marks_at_macroscopic_translates/_index|L14137]]
and [[theory/models_computation/tao_power_rate/L14165_three_macroscopic_translates/_index|L14165]]
and the close-pair comparison in
[[theory/models_computation/tao_power_rate/L14621_three_sites_under_the_subspace_theorem_alone/_index|L14621]]
use the finite-place Subspace Theorem. The fixed-mark cubes
in [[theory/models_computation/tao_power_rate/L14164_cube_averages_of_marks/_index|L14164]]
are distinct from the varying-function assumption.
This proof obtains all fixed orders, with the actual
counted partition for arbitrary shifts, without those
hypotheses. The block comparison and joint residue
limits are further conclusions.
[[theory/models_computation/tao_power_rate/L14694_low_frequency_window_digits_are_carries/_index|L14694]]
uses density of occupied cells to get arbitrary power
savings. Here a growing logarithmic number of detected
cells suffices for the different estimate used in (1).

**The search behind "new".** On 2026-12-26 the ledger,
theory, research and library pages were searched for
fixed lists, macroscopic shifts and translates, arbitrary
shifts, separated scales, residue posteriors, low-frequency
windows, counted agreement and terminal partitions, with
checks of the preceding entries and their references.
No outside literature search or priority claim is made.

## Standing

Proved, tier 0, recorded by Plasma AI. The result, the
relative Fourier argument and the two-list comparison
come from Plasma AI working texts by Astra writers.
An Astra second reader, independent of the writers and
this card's author, examined the relative proof through
the arbitrary-shift and simulation steps and supplied
the extension of the single deadline to $H/\sqrt b\to\infty$.
For that extension the second reader was this card's
Astra author, independent of its writer. The card author
derived the arguments here, including the replacement
of group selection by direct application of the covariance
estimate at a fixed remaining fraction. The readings
do not constitute an independent verification record.

**Dependency roles.** The supplied estimates below were
read and used at author-recorded standing, without a new
derivation of their underlying proofs.
`paper/parts/p07_machinery/two_paths_common_bits.tex`
supplies `eng_pair_lemma` for rational and integral shifts,
its moving-gap limit at the fair deadline, and
`two_paths_common_bits_drift` for the normalized intercept.
`paper/parts/p02_two_starts/pair_law.tex` gives
`pair_absolute_gap` for conditional continuity and
`tracks_restart` for one or two anchor counts and the
one-row phase mean.
`paper/parts/p02_two_starts/several_tracks.tex` gives
`tracks_label_densities` for the countable base law.
The phase entry bound `lem_phase_first_entry` from
`paper/parts/p02_two_starts/shifts_and_residues.tex` is
derived here for the required walk. The interval and
product inequalities `cube_cells`, `cube_four_frequencies`
and `cube_weighted_forms` in
`paper/parts/p02_two_starts/uniformity.tex` apply to the
real and imaginary parts after the one-row projection
argument.
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
and [[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814]]
give the limiting head law and summable reciprocal head
tail used only for entropy. Both are tier 0.

## How to verify

Read [[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/_proof|the proof]] in induction order.
In the transfer bound check the restriction to anchor
counts only for the baseline. In the rank comparison
check that all copies and auxiliary means use one
deterministic schedule, even after stops. At the single
deadline the late-piece estimate is integrated over
eligible histories. See the
[[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/evidence/_index|finite checks]] for the common
fractional draw and the counted partition.

## Roadmap

[[theory/models_computation/tao_power_rate/L15791_a_fair_word_for_fixed_lists_of_shifts/_index|L15791]]
gives the one-word comparison for the partition and
base labels even at bounded $H/\sqrt b$, under the
finite-place rational Subspace Theorem. It takes a
fixed list size and smallest integer shift zero.
It remains to quantify errors on rare
partitions with three or more surviving blocks.
