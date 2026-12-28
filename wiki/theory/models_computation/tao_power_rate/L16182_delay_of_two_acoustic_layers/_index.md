---
name: theory/models_computation/tao_power_rate/L16182_delay_of_two_acoustic_layers
desc: |
  One marked phase delay tests integrality on a positive
  shortcut ring. The largest delay on a nontrivial least
  positive integer lap exceeds three times the smallest. A joint
  cost estimate covers disjoint laps and escaping rays
  without excluding either.
tags: []
sources: []
id: L16182
statement: |
  Use T(x)=x/2 for even x and (3x+1)/2 for odd x, with numerator
  parity on rationals of odd reduced denominator. For a bit b
  put m=3^b/2 and r=(m-1)/(m+1).
  (a) At z=exp(it) the map w -> z(w-r)/(1-rw) sends phase
  derivative D at w(0)=1 to 1+mD. The unique affine calibration
  for both branches is D=4x+2. The delay error on x to y at bit b
  is (4y+2)-1-m(4x+2)=2(2y-3^b x-b). For a cyclic binary word
  of length S with p>0 ones put d=2^S-3^p, m_i=3^(b_i)/2.
  The unique periodic solution
  D_(i+1)=1+m_i D_i gives a T orbit x_i=(D_i-2)/4 of the sign
  of d with the prescribed bits. All delays and sites have one
  common reduced denominator q dividing abs(d). For d>0 one
  integral delay is equivalent to a positive integer lap.
  For d>0 and gcd(p,S)=1 the word with bits
  floor((i+1)p/S)-floor(ip/S) and its rotations have q=d.
  (b) On any vertex-disjoint collection of least positive integer
  cycles other than {1,2} and positive integer escaping rays
  starting prime to 3, the sum of ln(1+1/(3x)) over all odd sites
  is at most 553946013891/10^12. Every escaping ray has finite
  cost including any initial nonunit prefix. A least cycle as
  above has cost S ln 2-p ln 3, S=ceil(p log_2 3), and
  max D_i>3 min D_i, hence max x_i>=3 min x_i+2. The cost
  tends to zero along distinct such cycles. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T10:44:41Z
updated: 2026-12-27T10:55:41Z
---

# theory/models_computation/tao_power_rate/L16182_delay_of_two_acoustic_layers

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16182_delay_of_two_acoustic_layers/_proof|_proof]]: Differentiate the reflection map to recover the shortcut. Distinct
future dates pay for the cost of disjoint rays and cycles. Sorting
the delays forces a mechanical word at small contrast.

[[theory/models_computation/tao_power_rate/L16182_delay_of_two_acoustic_layers/evidence/_index|evidence/]]: Check the layer equations, mechanical denominators, first drops
below the floor and rounded terms in the disjoint path bound.

***

**One integral phase delay suffices to recover a positive
integer lap on a positive ring. Every least positive integer lap other
than the cycle through one has a delay ratio greater than three.**

## Statement

Use the shortcut $T(x)=x/2$ at even sites and $(3x+1)/2$ at
odd sites. On rationals of odd reduced denominator take parity
from the reduced numerator. For a bit $b$ put $m=3^b/2$ and
$r=(m-1)/(m+1)$.

**(a) Calibration.** At $z=e^{it}$ the reflection
$w\mapsto z(w-r)/(1-rw)$ sends the phase derivative $D$ at
$w(0)=1$ to $1+mD$. The unique affine relation intertwining
these updates with both shortcut branches is $D=4x+2$.
The error on a proposed edge from $x$ to $y$ with bit $b$ is
$$
 (4y+2)-1-m(4x+2)=2(2y-3^b x-b).
$$

For a cyclic word of length $S$ with $p>0$ ones set
$d=2^S-3^p$ and $m_i=3^{b_i}/2$. The periodic solution of
$D_{i+1}=1+m_iD_i$ is unique. The sites $x_i=(D_i-2)/4$
form a rational shortcut orbit with the prescribed bits and
the sign of $d$. All delays and sites have one common reduced
denominator $q$ dividing $|d|$. When $d>0$ an integral delay at
one marked site is equivalent to an integer lap. If also
$\gcd(p,S)=1$, then $q=d$ for every rotation of
$$
 b_i=\lfloor(i+1)p/S\rfloor-\lfloor ip/S\rfloor .
$$

**(b) Disjoint paths.** Consider any vertex-disjoint collection
of positive integer cycles other than $\{1,2\}$, each taken at
its least period, and positive integer rays tending to infinity
with initial site prime to three. With natural logarithms,
$$
 \delta(P)=\sum_{x\text{ odd on }P}\ln(1+1/(3x)),\qquad
 \sum_P\delta(P)\le\frac{553946013891}{10^{12}}.
$$
An escaping ray starting at a multiple of three still has finite
cost. The joint bound applies after deleting the prefix through
its first odd departure.

On each of these cycles of length $S$ with $p$ odd departures,
$$
 \delta(P)=S\ln2-p\ln3,\qquad S=\lceil p\log_2 3\rceil,
 \qquad \max_i D_i>3\min_i D_i,\qquad
 \max_i x_i\ge3\min_i x_i+2 .
$$
The cost tends to zero along any sequence of distinct such cycles.

## What it says

The two reflection coefficients are $-1/3$ and $1/5$.
In the integer case, a delay ratio at most three would separate
odd from even sources in the sorted list of sites. The rank
permutation would force the displayed floor differences. Their
denominator leaves only the lap through one.

## What it does not give

The contrast concerns all shortcut sites. It need not hold
for rational laps. The joint estimate counts no shared tail twice.

## What was on file and what is new

[[theory/g0_cycles/L15502_cycles_and_escaping_components/_index|L15502]]
already gives a stronger joint bound with a supremum per
escaping component. Here the proof charges disjoint future dates
on an open path using a local descent check below $9\cdot2^{19}$.
On its stated inputs,
[[theory/g0_cycles/L15499_fixed_distance_bounds_for_odd_spread/_index|L15499(A)]]
already gives a stronger spread bound on the odd sites.
[[theory/models_computation/unit_return_trace/L8151_mechanical_word_denominator/_index|L8151]]
treats the mechanical denominator by odd gaps in its range.
Here the calibration reads the denominator from one delay.
Sorting all shortcut sites and comparing the final two bits
of two rotations gives an independent contrast test.

## Standing

Proved, tier 0. The argument comes from working notes on acoustic
transfer and reciprocal sums. The card author derived the phase
law, periodic closure, denominator test, height truncation,
octave bounds, and rank argument. The finite descent and rounded
sums rely on the [local evidence](evidence/_index.md).
A separate GPT-6.3 Astra reader examined the source independently
of its writer and the card author. This reading does not establish
a higher tier. The card author did not independently enumerate
the descent range or replay the finite certificates.

**Dependency roles.** None. The [proof](_proof.md) derives its
cost bound directly. The cited earlier estimates serve only as comparisons.

## How to verify

Check the parity of each numerator and the two rotations with
a common prefix of length $S-2$. First prove finiteness with a
height cutoff before removing the charge for sites beyond it.
From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16182_delay_of_two_acoustic_layers/evidence/main.py
~~~

The full check covers odd starts from $3$ through $4718591$
and the rounded contributions to the cost bound. The argument
for the infinite tail is analytic.

## Roadmap

The contrast test leaves larger ratios possible. Excluding all
remaining integer laps is the open target
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]].
