---
name: theory/models_computation/tao_power_rate/L15783_first_visits_at_matching_scales
desc: |
  For two starts from one real argument, bound the chance
  of an exact clock difference or an exact pair at distinct
  labels. One multiplier covers at most a fraction of order
  y/sqrt(N) of a strict first-visit list at fine precision.
tags: []
sources:
  - "J.-H. Evertse and R. G. Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), (1.1)"
id: L15783
statement: |
  Assume the finite-place rational Subspace Theorem at
  infinity, two and three. Use T(2x)=x, T(2x+1)=3x+2 on
  positive integers, binary logs and J_t the odd count
  before date t. Visits include date zero.
  (a) Let D consist of all positive v with 2^(j/16) T^j v
  >=v for every j>=0. Stop each path at first entry into
  D union F for the same set F of at most two positive
  integers. Record its site v_i and M_i=t_i-2J_(t_i)
  at entry date t_i. For one uniform real U in [1,2)
  take starts floor(A_i U) with A_i>0, w=min_i log A_i
  large and |log(A_1/A_2)|<=w^.60. Let Pi be M_1-M_2
  for r=1 or (M_1,M_2) for r=2. For every partial function
  a from positive integers to Z^r, the probability that
  v_1 differs from v_2, v_2 is in the domain and Pi=a(v_2)
  is O(w^(-r/2)) uniformly. The same holds for starts
  s_i u on one uniform integer u in [A,2A), A>=1,
  w=min_i log(s_i A) large, for odd positive integers
  s_i with log s_i<=C log w for fixed C>0, uniformly
  with constants allowed to depend on C.
  (b) Take odd positive y,z prime to three with disjoint
  visitor sets and large integer N>=2 log y. List starts
  x<=2^N first visiting y by 5N at date t with
  T^(t-j)x>2^(j/16)y for 1<=j<=t. List starts x'<=2^N
  first visiting z by 6N without that restriction. Set
  D_y(x)=x 3^J_t/(2^t y) at first visit and similarly D_z.
  For any lambda>0 the fraction of the first list admitting
  an entry x' of the second with lambda D_y(x)(4/3)^k/D_z(x')
  between 1/(1+delta) and 1+delta inclusive for some integer k
  is O(y/sqrt N) uniformly, delta=2^(-N)/N^2. Witnesses
  may be reused. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14134, L14135]
created: 2026-12-27T03:23:47Z
updated: 2026-12-27T03:23:47Z
---

# theory/models_computation/tao_power_rate/L15783_first_visits_at_matching_scales

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15783_first_visits_at_matching_scales/_proof|_proof]]: At each scale compare the counts with two independent
walks, keeping a uniform upper bound for each output.
A heat kernel controls the accumulated clock error.
Count nearly matching ratios in narrow sectors.

[[theory/models_computation/tao_power_rate/L15783_first_visits_at_matching_scales/evidence/_index|evidence/]]: Test affine lifts at unequal dates, stopped clocks,
suffix addition and exact first-visit ratios.

***

**Two paths can share their entire starting argument
and still have small probabilities for exact clock
values at distinct labels.** The clock counts even
departures minus odd ones. Prescribing its difference
costs an inverse square root of the log height.
Prescribing both readings costs an inverse log height.

## Statement

Assume the finite-place rational Subspace Theorem at
infinity, two and three. Use binary logs and the shortcut
map $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers.
Write $J_t(x)$ for the odd count before date $t$.
Count visits from date zero.

**(a) Stopped clocks.** Put
$$
 D=\{v\ge1:2^{j/16}T^jv\ge v\text{ for all }j\ge0\}.
$$
Use any common set $F$ of at most two positive integers.
For starts $X_i$, $i=1,2$, stop at the first visits to
$D\cup F$, recording dates $t_i$, sites $v_i$ and
$M_i=t_i-2J_{t_i}(X_i)$. Take
$$
 X_i=\lfloor A_i U\rfloor,\qquad w=\min_i\log A_i,\qquad
 |\log(A_1/A_2)|\le w^{.60}
$$
with one uniform real $U$ on $[1,2)$ and positive real
coefficients. Write $\Pi(M)=M_1-M_2$ for $r=1$ and
$\Pi(M)=(M_1,M_2)$ for $r=2$. For every partial function
$a$ from positive integers to $\mathbb Z^r$,
$$
 \Pr(v_1\ne v_2,\ v_2\in\operatorname{dom}a,\
                       \Pi(M)=a(v_2))\ll w^{-r/2}
$$
uniformly for large $w$. The same holds with $X_i=s_i u$
for a common uniform integer $u$ on $[A,2A)$, $A\ge1$,
$w=\min_i\log(s_i A)$ large, and positive odd integers
$s_i$ satisfying $\log s_i\le C\log w$ for fixed $C>0$.
In this case the bound may depend on $C$.

**(b) Matching products.** Let $y,z$ be odd positive
integers prime to three with disjoint sets of visitors.
For large integers $N\ge2\log y$ use two lists.

* Take all $x\le2^N$ first reaching $y$ at $t\le5N$
  with $T^{t-j}x>2^{j/16}y$ for $1\le j\le t$.
* Take all $x'\le2^N$ first reaching $z$ by $6N$.

Record $D_y(x)=x3^{J_t(x)}/(2^ty)$ and likewise $D_z(x')$
at the respective first visits. For $\delta=2^{-N}/N^2$
and one common $\lambda>0$, the fraction of the first
list admitting some second entry and some $k\in\mathbb Z$
with
$$
 (1+\delta)^{-1}\le\lambda\frac{D_y(x)}{D_z(x')}
                               (4/3)^k\le1+\delta
$$
is $O(y/\sqrt N)$ with an absolute constant. Different
first entries may use the same second entry.

## What it says

A first stop on the second path can precede the target
by many steps. Its site alone determines the remaining
clock. Allowing the prescribed value to depend on this
site removes any need to estimate that delay.

## What it does not give

With equal coefficients the clock difference is always
zero, so distinct labels matter. Part (b) compares finite
lists. It gives no bound here for matching against their
entire limiting closed support and no lower bound that
forces the visitor sets to intersect.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14174_reading_a_first_visit_backwards/_index|L14174]]
separates distinct dilates of one limiting correction
measure. Here both starts use a common input at possibly
varying scales. The estimates keep exact integer clocks
and allow the multiplier to vary with the finite lists.
This comparison concerns the first-visit and stopped-clock
results in the corpus. No literature search was made.

## Standing

Proved at tier 0 under the stated hypothesis, recorded
by Plasma AI. The source argument is *A square-root
bound without logarithms on distinct stopped labels*.
One Astra reader independent of the source writer and
the card author reviewed the two clock estimates and
the finite matching deduction under their cited inputs.
That reading covered the common stopping set, both
denominator cases, the heat estimate and the sector
count. It did not verify the paper inputs or this text.

The card author (GPT-6) derived the argument in both
parts, including the unequal-length Fourier estimate,
the uniform comparison on each output cell, the
summation over heights and labels, and the reduction
from near matches to exact ratios.
The estimates below were read at statement level
and used without rederiving them. The occupied-cell
argument was also read through the reduction to the
Subspace Theorem. No formal verification or
higher tier is claimed.

A separate GPT-6.3 Astra reader, independent of the source
and card authors, reconstructed the estimates for a shared
input and the matching argument for stopped labels from the
working proofs at the stated inputs.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
at tier 0 bounds failure at each integer comparison
in (a), also used in (b). The rational displacement
version is `eng_pair_lemma` in
`paper/parts/p07_machinery/two_paths_common_bits.tex`.
Both parts use `lem_occupied_cells` in
`paper/parts/p02_two_starts/shifts_and_residues.tex`
under the
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place Subspace Theorem in Evertse and Ferretti (1.1)]]
over $\mathbb Q$ at infinity, two and three with fixed
forms for each subdivision and exponent $1/8$. The
library checked its statement against the print and
assumes the proof. In
`paper/parts/p04_backward_tree/first_arrivals_uniform.tex`,
`strict_uniform_upper` bounds the label masses in (a).
The modulus-one case of
[[theory/models_computation/tao_power_rate/L14134_first_visits_in_growing_residue_classes/_index|L14134]]
at tier 0 supplies the first list in (b).

## How to verify

In the [[theory/models_computation/tao_power_rate/L15783_first_visits_at_matching_scales/_proof|proof]]
check the conditional estimates on a single row in §3,
the unconditioned bound at equal slopes in §5, and the
first entrance to each ball in §6. The
[[theory/models_computation/tao_power_rate/L15783_first_visits_at_matching_scales/evidence/_index|finite checks]]
exercise the parity and first-visit identities.

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15783_first_visits_at_matching_scales/evidence/main.py
```

## Roadmap

A lower bound above this order for each putative least
missed unit against the target one would contradict
disjointness. No such lower bound is known here.
