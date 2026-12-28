---
name: theory/g0_cycles/L15822_inverse_distances_over_all_rotations
desc: |
  Bound the number of rotations near a lap in Hamming
  distance. The sum of inverse powers of all nonzero
  rotation distances tends to zero on growing integer
  laps under the stated bounds.
tags: []
sources: []
id: L15822
statement: |
  Use positive integer T(2v)=v,T(2v+1)=3v+2 and binary logs.
  On a nontrivial least lap of length A put H=log(2 max x_i),
  d_l the number of unequal departure parities at dates i and
  i+l modulo A and N_D the number of l with d_l<=D including
  zero. Use integer 1<=D<=A. Then d_l H>=A for l nonzero.
  Assume the finite-place rational Subspace Theorem. Then
  min_(l nonzero) d_l H/A tends to infinity with A, and for
  any fixed C>0 eventually two rotations at shorter separation
  s<=CA/H have unit edit distance exactly 2s.
  Assume also |a-k log 3|>>k^(-w) for every integer a and k>=1
  with fixed w>1. Put alpha=1/(1+w), beta=1+sqrt(5)/2.
  Then N_D<=beta D eventually for D<=C sqrt A, and
  sum_(l=1,...,A-1) 1/d_l^(2-alpha) tends to zero.
  For all D, N_D<<A(D/A)^alpha without using the Subspace
  Theorem. L15339 gives w=91/20 and 2-alpha=202/111.
  The L15504 prime estimate gives w=4.12 and
  2-alpha=231/128. For any cyclic binary word and any N>beta D
  distinct shifts modulo A with distances <=D from it
  there is a word of period
  p=gcd(A,these shifts)<=A/N differing at most
  D/(1+sqrt(1-2D/N)) times. For p=1 and minority density u>0
  the shift count N is at most max(beta,1/(2u(1-u)))D,
  including when N<=beta D. [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L15818, L13628, L15339, L15504]
created: 2026-12-27T00:43:37Z
updated: 2026-12-27T01:06:07Z
---

# theory/g0_cycles/L15822_inverse_distances_over_all_rotations

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15822_inverse_distances_over_all_rotations/_proof|_proof]]: Use repeated alignments for the first distance bound.
Round to a periodic word when many rotations are close,
then sum the two distance ranges separately.

[[theory/g0_cycles/L15822_inverse_distances_over_all_rotations/evidence/_index|evidence/]]: Check the rounding inequalities, overlap identity,
alignment drift and averaging across the seam.

[[theory/g0_cycles/L15822_inverse_distances_over_all_rotations/rounding|rounding]]: Count opposite pairs in a sum of two shifts. Round
a local average to a word invariant under every
chosen shift and bound the number of changes.

***

**Across all nonzero rotations of the parity word of
a least integer lap, the sum of the inverse Hamming
distances to the power $202/111$ tends to zero.
With the stated prime estimate one can lower the
power to $231/128$.**

## Statement

On positive integers take $T(2v)=v$, $T(2v+1)=3v+2$.
Let $A$ be a least period, $K$ the number of odd sites,
$b_i$ the departure parities with indices modulo $A$,
$H=\log(2\max x_i)$ with binary logs, and
$\theta=\log 3$. Define
$$
 d_l=\#\{i:b_i\ne b_{i+l}\},\quad
 \Lambda_D=\{l:d_l\le D\},\quad N_D=|\Lambda_D|.
$$
Include zero in $\Lambda_D$. Use integer $1\le D\le A$.
Take limits as $A\to\infty$ through nontrivial cycles.

### Individual rotations and edits

For every nonzero $l$, $d_l H\ge A$. Assume the finite-place
rational Subspace Theorem. Then
$$
                 \min_{l\ne0} d_l H/A\longrightarrow\infty .      \tag{1}
$$
For every fixed $C>0$, for sufficiently long laps and
all rotations at shorter separation $s\le CA/H$, the
edit distance of the two full linear words is exactly
$2s$. Each substitution, insertion and deletion costs one.

### All rotations at once

Suppose also
$$
       |a-\theta k|\gg k^{-w}
       \quad(a\in\mathbb Z,\ k\ge1),\qquad w>1,                 \tag{2}
$$
with fixed $w$ and constant. Put $\alpha=1/(1+w)$ and
$\beta=1+\sqrt5/2$. Then

1. For every fixed $C>0$ and all sufficiently long laps,
   $N_D\le\beta D$ throughout $1\le D\le C\sqrt A$.
2. In the whole range $1\le D\le A$,
   $N_D\ll A(D/A)^\alpha$.
3. The following sum over the entire lap tends to zero.
   $$
                    \sum_{l=1}^{A-1}d_l^{-(2-\alpha)}
                         \longrightarrow0 .                     \tag{3}
   $$

By [[theory/g1_tower/L15339_rank_in_arbitrary_plateau_windows/_index|L15339]], (2) holds with $w=91/20$, hence
$2-\alpha=202/111$. The prime estimate in
[[theory/g0_cycles/L15504_adaptive_slices_for_odd_spread/_index|L15504]] gives (2) with $w=4.12$,
hence $2-\alpha=231/128$. Part 2 needs (2) and no
Subspace Theorem.

### A finite alternative

For any cyclic binary word, if $N_D>\beta D$ then there
is a word of period $p=\gcd(A,\Lambda_D)\le A/N_D$
differing in at most
$$
                  D/(1+\sqrt{1-2D/N_D})
$$
positions. The same assertion holds for any nonempty
subset of the shifts with distances at most $D$, using
its cardinality in place of $N_D$ and its own gcd.
For a nonconstant word of minority proportion $u$,
if $p=1$ then
$$
                   N_D\le\max(\beta,1/(2u(1-u)))D.
$$
These last statements require no arithmetic input.

## What it says

[[theory/g2_divergence/L14026_aligning_shortcut_parities/_index|L14026]] gives distances for rotations of rational laps
on a scale involving the logarithm of the length and
the denominator. A second such scale, with a
hypothesis on hyperplanes, is in [[theory/g0_cycles/L15424_parity_distance_and_block_edits/_index|L15424]]. Here
the additional scale for exact
edit distance is the length divided by the log height
of the largest integer site. The sum in (3) is
unnormalized. Its conclusion requires controlling the
number of small distances as well as their minimum.
For example, for any $s\ge2-\alpha$ and any nonnegative
weights $w_l$ with $\sum_{l\ne0}w_l^{s/(s-1)}\le1$,
Hölder's inequality gives $\sum_{l\ne0}w_l/d_l=o(1)$.

## What it does not give

There is no assertion of an effective threshold for (1)
or (3). The weighted sum leaves open a power lower bound
for every individual rotation, including offset one.
These estimates do not exclude every nontrivial cycle.

## Standing

Proved at tier 0. No independent verification is filed.

The statement and proof arose in joint work using GPT-6.3 Astra.
A separate reader using the same model examined the edit window,
the rounding constant and the endpoint sum independently of the
writers and the card author. The card author derived the
argument here and is responsible for its final form.

**Dependency roles.** [[theory/g0_cycles/L15818_matching_paths_with_a_choice_of_clock/_index|L15818]] excludes bounded edit cost
on a window of many matches with small starting logs.
The finite-place rational Subspace Theorem is used
through that comparison. [[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_index|L13628]](1a) bounds the
positive lap correction by one without a verification
hypothesis.
Section 8 of the proof of [[theory/g1_tower/L15339_rank_in_arbitrary_plateau_windows/_index|L15339]] supplies (2)
at $w=91/20$. The stronger instance uses [[theory/g0_cycles/L15504_adaptive_slices_for_odd_spread/_index|L15504]]
under its prime estimate alone. The argument below repeats
the height conversion under (2), so it does not require
that particular instance for general $w$.

## How to verify

Read the [proof](_proof.md) and the [rounding argument](rounding.md).
In the latter, check that a pair of opposite letters
is charged in only one direction. In the sum check the
order of the two limits at the square root of the period.
From the repository root run

```sh
uv run --no-sync python wiki/theory/g0_cycles/L15822_inverse_distances_over_all_rotations/evidence/main.py
```

The [evidence page](evidence/_index.md) describes the checks.

## Roadmap

No mathematical obligation remains for this statement.
