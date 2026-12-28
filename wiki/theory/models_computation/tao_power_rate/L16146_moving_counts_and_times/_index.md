---
name: theory/models_computation/tao_power_rate/L16146_moving_counts_and_times
desc: |
  A finite family of moving powers of three has jointly
  coalescing landing times. Exact times identify permanent
  classes, and the classes have independent landing sites
  and first-visit records in the limit.
tags: []
sources:
  - "J.-H. Evertse and R. G. Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), (1.1)"
id: L16146
statement: |
  Assume the rational Subspace Theorem at infinity, 2 and 3.
  Use T(2x)=x, T(2x+1)=3x+2, J_t the odd departures before t,
  theta=log_2 3, gamma=1-theta/2, M=sqrt(B)/(2 sqrt(gamma)),
  sigma_B=theta M/gamma. For real B tending to infinity take
  v uniform among integers in [2^B,2^(B+1)). Take a fixed
  number of starts Y_i=3^j_i v+I_i with deterministic integers
  j_i>=0, j_i/M -> z_i finite, ln(2+abs(I_i))=o(B).
  Two starts are permanently joined if site and J_t+j_i
  agree at some common time. Write h for the earliest t
  minimizing 2^(t/16) T^t x, Lambda=T^h x. Fix a finite set
  F of positive integers. Let W be the first site in F or
  {x:Lambda(x)=x}, whichever comes first, and t_F the first
  hit time of F, missing on avoidance, including time zero.
  The law of W for uniform starts up to X has a natural limit.
  Jointly, the permanent partition, W labels and the clocks
  (t-B/gamma)/sigma_B and (gamma (j_i+J_t)-B/2)/M for
  t=h,t_F (both missing on avoidance for t_F) converge to
  the following law. Run standard Brownian motions from the
  z_i, coalescing at contact. Partition by position at time
  one. Give each block an independent W of its natural law,
  independent of the motions. Read Lambda, the first site of
  F or component on a miss and the signed delay t_F-h on hits
  from that label. Both clocks at each present date equal
  the block endpoint. With probability tending to one equality
  of h gives the permanent partition, all members of a block
  have equal W and equal exact (t,site,j_i+J_t) at both dates
  including missing symbols, and two hitting blocks have
  distinct t_F. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14130, L14131, L14135, L14720, L15497]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16146_moving_counts_and_times

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16146_moving_counts_and_times/_proof|_proof]]: Keep the initial exponent as a count on the identity
polynomial. Transfer delayed integer records to a common
terminal octave, average the marks and classify exact ties
using the marginal probability of permanent agreement.

[[theory/models_computation/tao_power_rate/L16146_moving_counts_and_times/evidence/_index|evidence/]]: Iterate through the delay on all words in a short period.
Check agreement of both clocks on ensuing hits and recover
the tilted and target records from a common earlier site.

***

**For moving powers of three the first tilted minimum gives a
clock that distinguishes permanent classes with high probability.**

## Statement

Assume the finite-place rational Subspace Theorem at $\infty,2,3$.
On positive integers use $T(2x)=x$, $T(2x+1)=3x+2$. Let $J_t$
count odd departures before step $t$. Put
$$
 \theta=\log_2 3,\quad\gamma=1-\theta/2,\quad
 M=\frac{\sqrt B}{2\sqrt\gamma},\quad \sigma_B=\frac{\theta M}\gamma .
$$
Take $v$ uniform on the integers with $2^B\le v<2^{B+1}$ for real
$B\to\infty$. Use a fixed finite list of starts
$$
 Y_i=3^{j_i}v+I_i,\qquad j_i\ge0,\qquad j_i/M\to z_i,\qquad
                    \ln(2+|I_i|)=o(B).
$$
The $j_i,I_i$ are deterministic integers and the $z_i$ are finite,
possibly equal. Join two indices permanently if
$(T^tY_i,j_i+J_t(Y_i))$ agree at any common date $t\ge0$.

Write $h(x)$ for the first minimizer of $2^{t/16}T^t x$ over integer
$t\ge0$, $\Lambda(x)=T^{h(x)}x$, and $D=\{x:\Lambda(x)=x\}$.
Fix a finite set $F$ of positive integers, possibly empty. Let $W$
be the first site in $D\cup F$, and $t_F$ the first time in $F$.
Both allow time zero. Write a missing symbol for $t_F$ on avoidance.
The label $W$ has a limiting probability law $\mu$ for uniform
positive starts up to $X\to\infty$. It determines the following data.

- The tilted site $\Lambda$.
- The first site in $F$, or the meeting component on a miss. Two
  sites are in one component if their forward orbits intersect.
- On a hit, the signed delay $t_F-h$.

**Joint limit.** The permanent partition, the labels $W$ and the
two clocks
$$
 \frac{t-B/\gamma}{\sigma_B},\qquad
 \frac{\gamma(j_i+J_t(Y_i))-B/2}{M}                              \tag{1}
$$
at $t=h(Y_i)$ and $t=t_F(Y_i)$ converge jointly in distribution.
Both clocks at a missing date are missing. Use the usual topology
for real values and the discrete topology for labels, partitions
and missing symbols. The limit is as follows.

1. Run standard Brownian motions from $z_i$ to time one, independent
   up to contact and identical thereafter. Equal starts move together.
   Partition the indices by their endpoints.
2. Give each block an independent label of law $\mu$, independent
   of the motions. Read the data above from this label.
3. Both clocks at every present date have the value of the block
   endpoint.

**Exact agreements.** With probability tending to one, equality of
$h$ alone gives the permanent partition. Members of each block have
the same $W$ and the same exact triples $(t,T^tY_i,j_i+J_t(Y_i))$
at both dates, allowing a missing triple on avoidance. Distinct
hitting blocks have distinct dates $t_F$.

## What it says

The intercepts may be larger than any power of $B$. The clocks
can retain a common elapsed time and a common prior count by adding
them back to the exact triples. The joint label keeps the dependence
between the tilted site and a visit to $F$ on the same path.

## What it does not give

The list length is fixed. The error tends to zero in absolute terms.
This supplies no relative estimate conditional on rare separation.

## What was on file and what is new

L14720(b) gives the permanent partition and labels for distinct
scaled positions and polynomially bounded relative intercepts.
[[theory/models_computation/tao_power_rate/L15497_first_hits_on_polynomial_progressions/_index|L15497]]
gives hit clocks on polynomial progressions with fixed
polynomials. The present statement joins the permanent partition
to the positions of the Brownian endpoints, including the exact
clock ties, for moving multipliers. The comparison is local to
the corpus.

## Standing

A GPT-6 card author read the working argument on marked windows
and derived the moving-count transfer below. The proof uses the
integer record comparison with a fixed input polynomial, and
recovers permanence from the marginal partition law. This is
an author record.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]
and
[[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131]]
give natural label laws and the single-path time scale.
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
bounds the cost of shifts.
[[theory/models_computation/tao_power_rate/L15497_first_hits_on_polynomial_progressions/transfer|L15497, word and delay estimates]]
supplies the sparse transfer for the identity polynomial.
[[theory/models_computation/tao_power_rate/L14720_permanent_classes_of_a_finite_family_on_the_integers/_index|L14720(b)]]
gives the marginal law of permanent agreement.
The [proof](_proof.md) specifies the two propositions in
`paper/parts/p02_two_starts/several_tracks.tex` used to pass to
Brownian paths and to average final labels. The
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place Subspace Theorem in Evertse and Ferretti (1.1)]]
is assumed over the rationals at $\infty,2,3$ with fixed forms in
each fixed dimension, as in the word estimates and the partition
input. The library checked its statement. Its proof is assumed.

## How to verify

Check the initial count shift and the change of clocks in
[Sections 2 and 3](_proof.md). Check the order of mesh and hold
choices, the averaging over a common real point, and the two
inclusions for exact ties. Run the [finite checks](evidence/_index.md).

## Roadmap

A uniform version for growing lists would require quantitative
control of the simultaneous transfers and of the final labels.
