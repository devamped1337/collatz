---
name: theory/g0_cycles/L15824_cycle_multiplicities_near_predicted_lines
desc: |
  Predict a line from each interval of odd counts.
  Bound the total exceptional multiplicity for all
  translates and obtain a common progression of
  offsets with many parity changes.
tags: []
sources: []
id: L15824
statement: |
  Use shortcut T on nonzero rational cycles of odd
  denominator, halving at even numerators, (3x+1)/2 at
  odd ones. Let A,K be least period and odd count,
  theta=log_2 3, eta=A-theta K. For both signs through
  denominator Q take U=Q^2 and the fixed
  1/2<sigma<.905947 from L15441(a)
  or sigma=H_2(1/theta) by its explicit estimate. For
  positive integer cycles tiled by 12,412 as in L15350
  take U=1 and sigma=.073074. Use the stated inputs.
  For H>=1 choose coprime k,p>0 with k<=2H and
  0<|delta|<1/(2H), delta=k theta-p. In any interval of
  length H and center x in K predict kA-pK=nearest(delta x)
  with ties down. Only O(U k^sigma) cycles fail anywhere
  over all centers, all with |eta|>=1/(4k). At arbitrarily
  large H the full count through K<=H is O(U H^sigma).
  In any nonempty finite list of such intervals, total
  length L, varied H,k,p, put k*=max k. Rank the distinct
  failing pairs by decreasing cycle multiplicity M_r.
  Then sum_(r>=j) M_r << U min(k*,1+L/j)^sigma for j>=1.
  On the line in a single interval the analogous tail is
  O(U (j |delta|)^(-sigma)) for j>=2, also j=1 in [0,H].
  Tiled cycles give O(H^.068098) distinct pairs off the
  line, O(H^.236551) distinct pairs in total per
  interval and O(H^.3324867) cycles through K<=H by
  L15339. The prime estimate in L15504 lowers the last
  two exponents to .219094 and .30106488 respectively.
  On positive integer laps let d_l count parity changes
  under rotation l. Assume the finite-place rational
  Subspace Theorem and |a-theta n|>>n^(-w) for integral
  a,n with n>=1, fixed w>1. Put b=1/(2w+2). For coprime
  positive k,p with 0<delta<1/k as k tends to infinity,
   d_(tp)/min(A^b,(k/t)^(1/(2w+1))) tends to infinity
  uniformly in 1<=t<=k/4 integral on all nontrivial laps
  with eta<1/(4k). For t<=C k^b and fixed C>0 use k^b as
  denominator. Use b=10/111 by L15339 or b=25/256 with
  the prime estimate in L15504.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L15441, L15350, L15823, L15339, L15504]
created: 2026-12-27T00:43:37Z
updated: 2026-12-27T01:06:07Z
---

# theory/g0_cycles/L15824_cycle_multiplicities_near_predicted_lines

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15824_cycle_multiplicities_near_predicted_lines/_proof|_proof]]: Use a gap threshold to predict the integer label of
a line. Count failing pairs in smaller strips and
apply a multiplicity bound. Approach the logarithm
from below to force nonzero residues.

[[theory/g0_cycles/L15824_cycle_multiplicities_near_predicted_lines/evidence/_index|evidence/]]: Check line labels, bounds on the number of failing
lattice points, multiplicities and common offsets.

***

**A line predicted from the center and length of an
interval carries all but $O(U k^\sigma)$ cycles in it.
The same exceptional set works at every center.
Approximating from below also gives a progression of
offsets with many parity changes on all surviving
positive integer cycles.**

## Statement

On rationals of odd denominator use the shortcut $T$,
halving on even reduced numerators and taking $(3x+1)/2$
on odd ones. Count each nonzero cycle once. Write $A$
for the least period, $K$ for the odd count in this
lap, $\theta=\log_2 3$ and $\eta=A-\theta K$.
Count cycles with the same pair $(K,A)$ separately
as its multiplicity.

Take any of the following collections, with the
corresponding parameters $U,\sigma$.

* Both signs through denominator $Q\ge1$. Take $U=Q^2$
  and the fixed $1/2<\sigma<0.905947$ supplied by
  [[theory/g0_cycles/L15441_cycle_counts_by_logarithmic_gap/_index|L15441]](a), with its
  inputs, including the finite-place rational Subspace
  Theorem. Alternatively take $\sigma=H_2(1/\theta)$,
  $U=Q^2$ by its explicit estimate. Here $H_2$
  denotes binary entropy.
* Positive integer cycles tiled by gap words $12,412$ as
  in [[theory/models_computation/tao_power_rate/L15350_cycles_at_the_mark_bound/_index|L15350]]. Use $U=1$, $\sigma=0.073074$ with its
  inputs including the finite-place rational Subspace
  Theorem.

### One choice for all centers

For real $H\ge1$ choose **any** coprime positive
integers $k,p$ with
$$
        k\le 2H,\qquad 0<|\delta|<1/(2H),
        \qquad \delta=k\theta-p.                                 \tag{1}
$$
Such choices always exist. For every interval $I$ of
length $H$ and center $x$ in the odd count coordinate
use the line
$$
              k A-p K=\operatorname{nearest}(\delta x),            \tag{2}
$$
breaking ties downward. The cycles which fail (2)
in **any** such interval containing $K$ number
$O(U k^\sigma)$ in total. One may discard just the
cycles with $|\eta|\ge1/(4k)$.

For $I=[0,H]$ the predicted pairs
are multiples of $(k,p)$. There are arbitrarily large
$H$, independent of the collection, at which the
**entire** number through $K\le H$ is $O(U H^\sigma)$,
including multiplicities.

### Distribution of the exceptions

Take any nonempty finite list of intervals as above,
allowing different lengths $H_i\ge1$ and choices
$(k_i,p_i)$. Put $L=\sum_i H_i$ and $k_*=\max_i k_i$.
Collect all distinct pairs which fail the prediction
in at least one listed interval containing their odd
count. Order their multiplicities $M_r$ decreasingly,
appending zeros. For $j\ge1$,
$$
             \sum_{r\ge j} M_r
                \ll U\min(k_*,1+L/j)^\sigma .                    \tag{3}
$$
For example, the number of these pairs of multiplicity
at least $B\ge1$ is
$$
              \ll U/B+(U L^\sigma/B)^{1/(1+\sigma)} .             \tag{4}
$$
On the predicted line of a single interval, let $N_r$
be the analogous ordered multiplicities. For $j\ge2$,
$$
                 \sum_{r\ge j} N_r\ll U(j|\delta|)^{-\sigma}.     \tag{5}
$$
In $[0,H]$ this also holds at $j=1$.

For tiled cycles the number of distinct pairs off
the predicted line in one interval is $O(H^{0.068098})$.
Including its line, the number of distinct pairs
is $O(H^{0.236551})$. The total number of tiled
cycles through $K\le H$ is $O(H^{0.3324867})$.
These last two bounds use [[theory/g1_tower/L15339_rank_in_arbitrary_plateau_windows/_index|L15339]]. With the prime
estimate in [[theory/g0_cycles/L15504_adaptive_slices_for_odd_spread/_index|L15504]] the exponents improve respectively
to $0.219094$ and $0.30106488$.

### A common progression of offsets

Now restrict to positive integer cycles and suppose
$|a-\theta n|\gg n^{-w}$ for integral $a$, $n\ge1$,
with fixed $w>1$ and constant. Assume the finite-place
rational Subspace Theorem. Put $b=1/(2w+2)$.
Use any coprime positive $k,p$ with
$0<k\theta-p<1/k$, taking $k\to\infty$.
Such choices occur infinitely often. Let $d_l$ count
unequal parities between the lap and its rotation by
$l$ dates.

Simultaneously on all nontrivial positive integer
cycles with $\eta<1/(4k)$, for all integers
$1\le t\le k/4$,
$$
       \frac{d_{tp}}{\min\{A^b,(k/t)^{1/(2w+1)}\}}
                   \longrightarrow\infty .                     \tag{6}
$$
In particular for each fixed $C>0$ and $1\le t\le Ck^b$
we have $d_{tp}/k^b\to\infty$ uniformly. Use
$w=91/20$, $b=10/111$ by [[theory/g1_tower/L15339_rank_in_arbitrary_plateau_windows/_index|L15339]]. The prime estimate
in [[theory/g0_cycles/L15504_adaptive_slices_for_odd_spread/_index|L15504]] permits $w=4.12$, $b=25/256$.
The same $O(U k^\sigma)$ bound covers all cycles
discarded here, taking $Q=1$ for the full positive
integer family. There is no coprimality assumption on
$A,K$ or on $tp,A$.

## What it says

[[theory/g0_cycles/L15015_periods_in_short_intervals/_index|L15015]] and [[theory/g0_cycles/L15441_cycle_counts_by_logarithmic_gap/_index|L15441]] count pairs in moving intervals,
allowing a collinear case. Here the possible line is
specified before seeing any cycles. A single budget
pays for the exceptions across all translates at a
fixed scale. Equation (3) gives a stronger bound after
removing high multiplicities. Equation (6) concerns
a common list of offsets chosen before seeing any
lap, using the same discarded set at that scale.

## What it does not give

These bounds give no scale-independent control of the
largest multiplicity in a translated interval.
A pair on the line need not occur. These estimates do
not exclude all nontrivial positive integer cycles.

## Standing

Proved at tier 0. No independent verification is filed.

The statement and proof arose in joint work using GPT-6.3 Astra.
A separate reader using the same model examined the simultaneous
exceptional set, multiplicity tails, signs and uniform offset
estimates independently of the writers and the card author. The
card author derived the argument here and is responsible for its
final form.

**Dependency roles.** [[theory/g0_cycles/L15441_cycle_counts_by_logarithmic_gap/_index|L15441]] bounds the number of
cycles above a given absolute log gap. [[theory/models_computation/tao_power_rate/L15350_cycles_at_the_mark_bound/_index|L15350]] gives
the odd site count in the tiled family for the analogous
bound. [[theory/g0_cycles/L15823_residues_of_offsets_times_the_odd_count/_index|L15823]] turns a small nonzero residue of an offset
times the odd count into (6). It uses the finite-place
rational Subspace Theorem in the divergence estimate.
Section 8 of the proof of [[theory/g1_tower/L15339_rank_in_arbitrary_plateau_windows/_index|L15339]] gives $w=91/20$.
[[theory/g0_cycles/L15504_adaptive_slices_for_odd_spread/_index|L15504]] gives $w=4.12$ under its prime estimate.

## How to verify

Read the [proof](_proof.md). Check the integer on the
left of (2), the off-line count before applying (3)
and the sign in (6). From the repository root run

```sh
uv run --no-sync python wiki/theory/g0_cycles/L15824_cycle_multiplicities_near_predicted_lines/evidence/main.py
```

The [evidence page](evidence/_index.md) describes the checks.

## Roadmap

No mathematical obligation remains for this statement.
