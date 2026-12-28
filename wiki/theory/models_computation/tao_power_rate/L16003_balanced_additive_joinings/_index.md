---
name: theory/models_computation/tao_power_rate/L16003_balanced_additive_joinings
desc: |
  Distinct sites with equal integer sums and equal survival
  product sums can realize the full marginal on each coordinate.
  The limiting joint law is singular relative to independence,
  while every projection omitting two or more coordinates has a
  density relative to the corresponding product. The selected
  tuples have vanishing proportion.
tags: []
sources: []
id: L16003
statement: |
  Use T(2x)=x,T(2x+1)=3x+2 on positive integers. B is the
  whole basin of one stopped on first arrival or one full
  class under eventual meeting at possibly unequal dates
  with a simple infinite future, if any. A(x) is the product
  of 3y/(3y+1) at odd departures before the stop or forever.
  Let P be the weak limiting distribution of A on the odd
  starts in B through X. Write K=supp P and a=min K.
  (a) For each integer h>=2 there is a probability on 2h
  marks, each marginal P, with equal sums on the two halves.
  Relative to the corresponding independent products, every
  projection on at most 2h-2 coordinates is absolutely
  continuous, and every projection on 2h-1 or 2h coordinates
  is singular. A separate such law gives equal products.
  (b) The sum law can be chosen as the limit of uniform mark
  vectors from finite sets of distinct ordered tuples of
  pairwise distinct sites in B, all 1 mod 6. Set sizes and
  minimum sites tend to infinity. In each tuple the integer
  sums also agree, the heights x/A(x) coincide, and the sites
  reach one common site at equal time and equal odd count.
  In full boxes [1,M]^(2h) under integer sum equality and
  membership in B the limiting marks are independent P.
  For any probability pi on K^(2h) the greatest limiting
  fraction selectable with that weak limit is the reciprocal
  essential supremum of its density relative to P^(tensor 2h),
  zero without a bounded density. Zero fraction is attainable
  with growing set size.
  (c) For fixed sufficiently large integer H, take v in B
  at least H, prime to 3, having no later strict record
  at site >=H for the score 127t/128-J_t log_2 3, where J_t
  counts odd departures before t. Include date zero. Let
  R=2^N/3^(N/2), N even tending to infinity. Take all x=1
  mod 6 reaching v at record date N with J_N=N/2. Write m
  for their number. Then m is comparable to R/sqrt(N).
  The uniform law of x/R tends weakly to rho_v. The count
  of ordered balanced 2h-tuples in this cell with distinct
  sites is asymptotic to 6 m^(2h)/R times the squared L2
  norm of the h-fold convolution density of rho_v.
  (d) K is perfect and length null, with 0<a<max K=1.
  Each left endpoint of a bounded gap has a unique label A(v)
  among odd v in B prime to 3. Increasing rational function
  diffeomorphisms on open intervals identifying nonempty
  local pieces of K and another such support exactly are
  scalings. No nonpoint finite additive convolution factor
  of P has rational difference rank at most two. The k-fold
  sumset is [ka,k] for k>=17 and the k-fold product set is
  [a^k,1] for k>=33. For 0<r<R<=1-a and x in K the length r
  covering number in radius R is at least a positive B-dependent
  constant times (R/r)/(1+log_2(R/r))^2.
  (e) For mu=P or its natural log image, the first convolution
  power with an L2 density is between 2 and 13 inclusive.
  For k>=1 the difference of two independent k-sums has a
  bounded density iff the k-fold power has an L2 density.
  Its density is C^(2j) on the line iff the k-fold power
  has a Sobolev H^j density, j any nonnegative integer.
  [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L13897, L14135]
created: 2026-12-27T06:35:23Z
updated: 2026-12-27T06:38:41Z
---

# theory/models_computation/tao_power_rate/L16003_balanced_additive_joinings

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16003_balanced_additive_joinings/_proof|_proof]]: Control Fourier tails up to one lattice period of a record
cell. Pass from exact integer equalities to a measure on
a hyperplane and fill the prescribed marginal by symmetric
restrictions. Analyze the support using endpoints of gaps.

[[theory/models_computation/tao_power_rate/L16003_balanced_additive_joinings/evidence/_index|evidence/]]: Check simultaneous balanced equalities of sites and stopped marks,
signed projections, finite gaps, record cuts and edited edge charges.

***

**Equal sums of survival products can hold exactly on distinct
integer tuples while each coordinate retains its full limiting law.**

## Statement

Use the positive shortcut map $T(2x)=x$, $T(2x+1)=3x+2$. Use the
entire basin of one with first arrival as stop, or any full component
whose paths never repeat. A component consists of all starts whose
paths meet a given path, allowing unequal times. In the second case
the path continues forever. Define
$$
 A(x)=\prod_{\text{odd departures }y}\frac{3y}{3y+1},
 \qquad s(x)=\frac{x}{A(x)}.
$$
Write $P$ for the weak limit of $A(x)$ on uniform odd members
of the component $B$ through $X$. Put $K=\operatorname{supp}P$
and $a=\min K$.

**(a) Joinings.** Fix $h\ge2$. There is a probability with all
$2h$ marginals equal to $P$ and
$$
 \sum_{i=1}^h X_i=\sum_{i=h+1}^{2h}X_i
$$
almost surely. For this probability each projection onto $r$
coordinates is absolutely continuous relative to $P^{\otimes r}$
for $1\le r\le2h-2$, and singular for $r=2h-1,2h$.
A separate construction gives the same projection properties
with products replacing sums.

**(b) Integer realization and selection.** The additive law can be
realized as a weak limit of mark vectors on uniform finite sets of
ordered tuples with no repetitions. Each tuple consists of pairwise
distinct sites $n_i\in B$ congruent to one modulo six, with
$$
 \sum_{i\le h}n_i=\sum_{i>h}n_i,\qquad
 \sum_{i\le h}A(n_i)=\sum_{i>h}A(n_i),\qquad
 s(n_i)=s(n_1)\quad(1\le i\le2h).
$$
All sites in a tuple reach one common site after the same number of
steps with the same odd count. The minimum site and set size tend to
infinity. In contrast, the full uniform sample from $([1,M]\cap B)^{2h}$
subject only to the integer sum equality has independent limiting
marks. In this sample the maximum limiting fraction of outcomes
selectable with prescribed weak limit $\pi$ on $K^{2h}$ equals
$1/\|d\pi/dP^{\otimes 2h}\|_\infty$, interpreted as zero in the
absence of a bounded density. Even at fraction zero, growing samples
are possible.

**(c) One record cell.** Let $J_t$ count odd departures in the first
$t$ steps. A strict record beats all earlier values of
$127t/128-J_t\log_2 3$, starting with date zero. Fix a sufficiently
large integer $H$ and a site $v\in B$, $v\ge H$, prime to three,
with no strict record at a positive date at a site at least $H$ on
its future. For even $N$, put $R=2^N/3^{N/2}$ and take the $m$ starts
$x\equiv1\pmod6$ reaching $v$ at record time $N$ with $J_N=N/2$.
Then $m\asymp_v R/\sqrt N$, and the uniform law of $x/R$ tends to
a probability $\rho_v$. The number of ordered integer sum equalities
with $h$ terms per side and all $2h$ sites distinct in this cell is
asymptotic to
$$
 \frac{6m^{2h}}R\left\|\rho_v^{*h}\right\|_2^2.
$$
The norm is that of the convolution density in the scaled site
coordinate, before dividing by $s(v)$ to form the mark.

**(d) Support.** The perfect null set $K$ has hull $[a,1]$ with
$a>0$. Each bounded gap has left end $A(v)$ for a unique odd member
$v$ prime to three. A strictly increasing real rational function
mapping an open interval diffeomorphically onto another and mapping
the nonempty part of one such support there exactly onto the other
support there must be a scaling. The law admits no nonpoint finite
independent additive factor with site differences spanning at most
two dimensions over the rationals. The $k$-fold sumset fills
$[ka,k]$ for $k\ge17$ and the product set fills $[a^k,1]$ for
$k\ge33$. The length $r$ covering number of $K$ in radius $R$
about any point in $K$ is
$\gg_B (R/r)/(1+\log_2(R/r))^2$ for $0<r<R\le1-a$.

**(e) Convolution thresholds.** In the mark coordinate or its
natural logarithm let $n_2$ be the first convolution power of the
law $\mu$ with an $L^2$ density. Then $2\le n_2\le13$.
The difference of two independent sums of $k\ge1$ independent
draws each has a bounded density exactly for $k\ge n_2$. It has
a $C^{2j}$ density on the line exactly when $\mu^{*k}$ has a
Sobolev $H^j$ density, for each integer $j\ge0$.

## What it says

For four coordinates every pair has a density relative to the
independent pair. A triple is already singular. For example,
$419+409=421+407$ holds also after applying $A$ to each site,
because each reaches one after 28 steps with 12 odd departures.
The proof treats arbitrarily large sites and a nonatomic marginal.

Sections 16 to 19 of the [proof](_proof.md) give additional tests
for multiplicative factors, porosity, neighborhood Fourier norms,
and density regularity. They locate a possible failure of square
integrability in the multiplicity of record values at a common scale.
Section 21 gives finite transport tests for any closed constraint.

## What it does not give

Vanishing selection fraction is necessary for the singular joining.
The argument gives no simultaneous integer product identity, exact
value of $n_2$, or general indecomposability theorem. The conclusions about escape
apply only if such a component exists. The examples with altered
departures in sections 2 and 14 concern only their specified rules.
L526 and L529 remain open.

## What was on file and what is new

The comparison covers the statements on local mass, independent
convolution, odd residues, and equal-count meetings. Under the
finite-place rational Subspace Theorem,
[[theory/models_computation/tao_power_rate/L15452_local_mass_of_first_visit_marks/_index|L15452]]
gives a neighborhood law for first visits and for escape phases.
For comparison, [[theory/models_computation/tao_power_rate/L15460_fourier_decay_of_first_visit_marks/_index|L15460]]
treats Fourier decay and convolution densities on independent
inputs under the hypotheses there. The record argument here
controls frequencies through a lattice period at fixed count
and date. That is what allows the two exact equalities on
selected tuples. The support restrictions use exposed gap
endpoints and apply to local equality of supports.

## Standing

Proved at tier 0. No independent verification is filed.

The statement and argument come from the study of records,
exposed endpoints, and arithmetic couplings of the survival law.
Two separate GPT-6.3 Astra readings of that text, independent of
its writer and of the card author, covered sections 1 to 19 and
20 to 22 respectively. The card author derived the argument
including the use of the two inputs below. These readings concern
the source argument. They give no separate verification of the
integrated proof or the cited inputs.

**Dependency roles.** The joint residue estimate of
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897]]
removes ternary restrictions on starting sites while retaining
the final site and count. The equal-count meeting estimate of
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
controls the loss from translations of an initial block.

## How to verify

Read the [proof](_proof.md). Check the normalization in (20),
the omitted-pair density in section 21, and the period $R/6$ in
section 22. From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16003_balanced_additive_joinings/evidence/main.py
```

The [evidence page](evidence/_index.md) describes the finite scope.

## Roadmap

No further step is required for this claim. To identify $n_2$,
one would need additional control of the reciprocal counts in
(23) or the concentration of root values in (25) and (26).
