---
name: theory/models_computation/tao_power_rate/L15313_geometric_occupation_and_profiles
desc: |
  Samples at powers of 4/3 have a limiting profile law given by
  coalescing Brownian motions. For a mark of positive natural
  variance the limiting average law is equivalent to length
  on the interval spanned by the support of the mark.
  Almost every multiplier realizes every supported profile along
  subsequences of prescribed lengths.
tags: []
sources:
  - "J.-H. Evertse and R. G. Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), (1.1)"
id: L15313
statement: |
  Assume the finite-place rational Subspace Theorem at infinity,
  2, and 3. Use T(2n)=n, T(2n+1)=3n+2 on positive integers.
  A mark f is bounded real, unchanged by T except at finitely
  many sites, and zero on nonpositive integers. Put r=4/3.
  Write mu for its natural law, the limit in total variation
  on uniform integers 1 through X, S for the closed support of
  mu, p for its mean, and V for its variance. Group positive
  rational c by ratios in 2^Z 3^Z. Put
  X(c,d,k)=f(floor(c U r^k)+d) for integral d and positive k.
  (a) Take U>0 with any fixed absolutely continuous law. For a
  fixed finite list of c_i,d_i and integer sequences k_i/N -> s_i>0
  the joint law of X(c_i,d_i,k_i) tends in total variation to
  the following law. In each group insert standard Brownian
  particles at zero at ages s_i, moving towards age zero
  independently until meeting and together thereafter, joining
  ties immediately. Use independent groups. Give each final
  block in each group an independent draw from mu. The profiles
  t -> X(c,d,ceil(Nt)), 0<t<=1, converge jointly in law in the
  countable product of L^1 spaces to measurable versions of this
  process at ages t, identical within groups and independent
  across them.
  (b) The first N terms for c=1,d=0 have an average converging
  in law to the integral of that profile, of mean p and variance
  (2-sqrt(2))V. For a binary (0 or 1) mark its qth moment for
  integer q>=1 is E[p^K], K the final block count for q independent
  uniform ages in (0,1) in one group. If V>0 the law is
  equivalent to Lebesgue measure on [min S,max S] with density
  essentially bounded below by a positive constant on each
  compact interior interval.
  (c) Fix an unbounded set A of positive integers and a strictly
  increasing sequence of positive integers k_i with
  liminf_(N in A) k_N/N finite. For Lebesgue almost every U>0,
  simultaneously for all marks, the subsequential limits along
  N in A of t -> X(c,d,k_ceil(Nt)), jointly in L^1 for each
  rational c>0 and integer d, are exactly all measurable
  S-valued profiles, one arbitrary profile per group and shared
  within the group. A single subsequence works for all c,d for
  each chosen mark and target family. For binary marks with
  V>0 this fails in general if the sequence k_i can be chosen
  after U, even with k_i<=2i. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14133, L14135, L14138]
created: 2026-12-25T22:04:49Z
updated: 2026-12-25T22:04:55Z
---

# theory/models_computation/tao_power_rate/L15313_geometric_occupation_and_profiles

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15313_geometric_occupation_and_profiles/_proof|_proof]]: Insert a particle at each sampled height. Transfer the
resulting finite histories before passing to whole profiles.
Use random block weights to prove absolute continuity.

***

**At ratio $4/3$ averaging preserves a fixed fraction of the
variance. Almost every multiplier also gives every allowed
profile as a subsequential limit.**

## Statement

Assume the finite-place rational Subspace Theorem at
$\infty,2,3$. Use $T(2n)=n$, $T(2n+1)=3n+2$ on positive integers.
A mark $f$ is bounded and real, satisfies $f(Tx)=f(x)$ off a finite
set of positive integers, and is extended by zero to nonpositive
integers. Its law on a uniform integer in $[1,X]$ tends in total
variation to a probability $\mu$. Write $S$ for the closed support
of $\mu$, $p$ for its mean, and $V$ for its variance.

Put $r=4/3$. For rational $c>0$, integer $d$, and positive
integer $k$, use the same multiplier $U>0$ in all samples
$$
 X(c,d,k)=f(\lfloor cUr^k\rfloor+d).
$$
Two dilations belong to the same group when their ratio belongs
to $2^{\mathbb Z}3^{\mathbb Z}$.

**(a) Sampling law.** Give $U$ any fixed absolutely continuous
law. Take a fixed finite list of $c_i,d_i$ and positive integer
indices $k_i=k_i(N)$ such that $k_i/N\to s_i>0$. The joint law
of $X(c_i,d_i,k_i)$ tends in total variation to the following
experiment. In each group, at age $s_i$ insert particle $i$
at position zero. Run standard Brownian motions towards age zero,
independently until meeting and together thereafter. Join ties
immediately. Run different groups independently. Give each block
of particles together at age zero one independent draw from $\mu$.

The profiles
$$
 Y_N(c,d,t)=X(c,d,\lceil Nt\rceil),\qquad 0<t\le1,
$$
converge jointly in law in the countable product of
$L^1(0,1)$ spaces over all rows $(c,d)$ to measurable versions
of this experiment indexed by age $t$. Write $Y$ for one such
profile. Within a group the limiting profiles coincide, and
different groups have independent copies.

**(b) Occupation law.** The average $N^{-1}\sum_{i=1}^N X(1,0,i)$
converges in law to $B=\int_0^1Y(t)\,dt$, with
$$
 \mathbb E B=p,\qquad \operatorname{Var} B=(2-\sqrt2)V .
$$
For $f$ taking values in $\{0,1\}$ and each integer $q\ge1$,
$\mathbb E B^q=\mathbb E p^{K_q}$, where $K_q$ counts final
blocks at $q$ independent uniform ages in $(0,1)$ in one group.
For every mark with $V>0$, the law of $B$ is equivalent to
Lebesgue measure on $[\min S,\max S]$. Its density has a
positive essential lower bound on every compact interval in
the interior.

**(c) One multiplier.** Fix an unbounded set $\mathcal A$ of
positive integers and a strictly increasing sequence of positive
integers $k_i$ with
$$
 \liminf_{\substack{N\to\infty\\N\in\mathcal A}} k_N/N<\infty .
$$
For Lebesgue almost every $U>0$, simultaneously for all marks,
the joint subsequential limits of
$$
 t\longmapsto X(c,d,k_{\lceil Nt\rceil}),\qquad N\in\mathcal A,
$$
are exactly the measurable profiles with values in $S$ almost
everywhere, one arbitrary profile per group, shared within the
group. For each chosen mark and target family the same subsequence
gives $L^1$ convergence for every rational $c>0$ and integer $d$.
For a binary mark with $V>0$, allowing the sequence $k_i$ to be
chosen after $U$ can defeat this conclusion even with $k_i\le2i$.

## What it says

For the indicator of visiting one, a single miss would give
$S=\{0,1\}$. Thus even with a prescribed unbounded set of lengths,
almost every multiplier would realize the profile one on the
first half and zero on the second. At dilation five the two
halves could be reversed along the same subsequence. Separately,
the indicator of visiting five has positive natural variance
regardless of the fate of the orbits. Its only defect is at five.

## What it does not give

The lengths and sampled indices in (c) are fixed before the
null set. The probability law in (a) uses the full sequence for
the profile limit. It need not describe a selected subsequence
of indices. No conclusion for a specified multiplier such as
$U=1$ follows. A mark with a finite defect need not distinguish
a failure of convergence.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14138_marks_at_polynomial_arguments/_index|L14138]]
has fixed polynomials and starts all particles at once.
[[theory/models_computation/tao_power_rate/L14141_simultaneous_geometric_orbit_sampling/_index|L14141]]
gives the two extremes for binary marks, even simultaneously
over all $k_i=O(i)$ chosen after the multiplier. Its proof
uses persistence on a block. The paper version in
`geometric_progressions_simultaneous` gives each positive-mass
constant target for bounded marks. Here particles enter at different
ages. The resulting law gives the distribution of the average
and the full set of profile limits for fixed index sequences.
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]]
gives a relative asymptotic for permanent disagreement for
affine pairs. The partition in (a) determines a limiting law of
marks and makes no such assertion about individual meetings.
A separate calculation of exact partition probabilities at a
finite date for a family on common fair digits concerns a
different event. Here the partition belongs to a limiting
experiment for the mark values.

**The search behind "new".** On 2026-12-25 the ledger, theory,
research, and library were searched for geometric sampling,
geometric orbits and progressions, powers of $4/3$, occupation
laws, and coalescing Brownian motions. The comparison includes
the proofs of L14138, L14141, and L14401 and the two-start
sections of the paper. Open submissions were also checked for
overlap. No external literature search was made or priority
claimed.

## Standing

Proved, tier 0, recorded by Plasma AI.
The proof derives the transfer with several rational dilations,
the law for bounded marks, and the assertion for selected
indices. It uses the paper's count estimates and Brownian
limits as inputs.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14138_marks_at_polynomial_arguments/_index|L14138]]
gives the natural mark law.
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
bounds label disagreement within each dilation group.
[[theory/models_computation/tao_power_rate/L14133_density_from_the_least_invariant_element/_index|L14133]]
gives positivity for a nonempty invariant set in the example.
The [[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place Subspace Theorem in Evertse and Ferretti (1.1)]]
separates sparse observations for the transfer in (a) and in
L14138. This uses fixed rational forms on each support over
$\mathbb Q$ at $\infty,2,3$. The library checked the statement
against the print and did not verify the proof.

## How to verify

Read [[theory/models_computation/tao_power_rate/L15313_geometric_occupation_and_profiles/_proof|the proof]].
Check the two length bounds separately. In a shared cell use
the same word for all active rows. For the density argument
condition first on the partition. For (c) check which choices
precede the null set and how the cuts move under selection.

## Roadmap

The laws leave open the estimate that would exclude even one
change of value in the limiting profiles for the mark of
visiting one.
