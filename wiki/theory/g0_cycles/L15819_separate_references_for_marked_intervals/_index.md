---
name: theory/g0_cycles/L15819_separate_references_for_marked_intervals
desc: |
  Compare one path to a separate rational reference on
  each of boundedly many intervals. Apply the estimate
  when the reference is given by a short period.
tags: []
sources:
  - "Pietro Corvaja and Umberto Zannier, On the length of the continued fraction for values of quotients of power sums, Journal de théorie des nombres de Bordeaux 17 (2005), no. 3, 737-748, p. 741, finite-place rational Subspace Theorem."
id: L15819
statement: |
  Assume the finite-place rational Subspace Theorem.
  For n tending to infinity take O(n) rational states with
  steps 2^d x'=3^p x+C, d,p nonnegative integers,
  |C|/3^p=O(1), sum(d+p)=O(n). At cuts let h,r be
  the cumulative sums of d,p, f=theta r-h, theta=log 3
  in binary logs. Choose k=O(1) nonempty disjoint marks
  in order. On each choose a separate rational start
  different from the actual one and apply the same affine
  steps. Assume these reference starts and ends have
  absolute sizes at most 2^o(n). After multiplication by
  a positive integer Q let all actual minus reference
  differences at marked starts and ends have a common
  denominator of sublinear bit length. On any gap put
  S=f(end)-min f, V=f(start)-min f over closed cuts.
  On the union I of the marks,
   h(I)<=log max(1,|x_initial|)+sum S+k log Q+o(n),
   theta r(I)<=log max(1,|x_final|)+sum V+k log Q+o(n),
  summing S over gaps before each mark and V over gaps
  after each mark. For marks following periodic words of
  sublinear length and total exponents, integral offsets
  C with the same bound and h+r>0 per period, the distinct
  reference may be the rational fixed point per period.
  Then Q may be the actual path's common denominator.
  [map: affine steps including shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T00:43:37Z
updated: 2026-12-27T05:05:52Z
---

# theory/g0_cycles/L15819_separate_references_for_marked_intervals

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15819_separate_references_for_marked_intervals/_proof|_proof]]: Normalize each difference using cumulative exponents.
Compare both endpoint divisibilities with the real
costs and bound the rotated periodic references.

[[theory/g0_cycles/L15819_separate_references_for_marked_intervals/evidence/_index|evidence/]]: Test periodic reference states, rotated carries and
normalization at both ends of each mark.

***

**Compare different parts of one path with separate
short periodic words. The forward bound charges gains
on the gap before each mark. The backward bound charges
them on the gap after each mark. The periods, phases and
densities of the comparison words can all differ.**

## Statement

Use binary logarithms, $\theta=\log 3$, and a path of
$O(n)$ rational states with steps
$$
  2^d x'=3^p x+C,\quad d,p\text{ nonnegative integers},
  \quad |C|/3^p=O(1),\quad \sum(d+p)=O(n)
$$
as $n\to\infty$. At cuts take $h,r$ to be the sums of
$d,p$ so far and $f=\theta r-h$. For any piece $G=[u,v)$
use
$$
     S(G)=f(v)-\min_{u\le j\le v}f(j),\qquad
     V(G)=f(u)-\min_{u\le j\le v}f(j).
$$
Put $H_+=\log\max(1,|x_{\rm initial}|)$ and
$H_-=\log\max(1,|x_{\rm final}|)$.

On $k=O(1)$ nonempty disjoint marks $I_i=[a_i,b_i)$
in order choose separate rational reference starts
$z_i^-\ne x_{a_i}$. Follow the same affine steps to
reference ends $z_i^+$. Assume
$\max(1,|z_i^\pm|)\le2^{o(n)}$ uniformly. Let $Q$
be a positive integer such that the differences of
actual and reference states at all marked endpoints,
multiplied by $Q$, have a common denominator of
sublinear bit length. No assumption on the intermediate
reference states or their legality is required.

Write $G_i^-,G_i^+$ for the gaps immediately before
and after $I_i$, using the outer endpoints at the edges.
Let $h(I),r(I)$ be totals on the marks. Under the
finite-place rational Subspace Theorem,
$$
 \begin{aligned}
 h(I)&\le H_++\sum_i S(G_i^-)+k\log Q+o(n),\\
 \theta r(I)&\le H_-+\sum_i V(G_i^+)+k\log Q+o(n).
 \end{aligned}                                                  \tag{1}
$$
Both errors are uniform for fixed bounds in the
hypotheses and prescribed sublinear error budgets.

### Periodic words

For integral $C$ on the reference periods the reference
can be the rational fixed point of any nonempty period
$W$ whose repetitions contain the mark, starting in
the right phase. Require
$$
      |W|+h(W)+r(W)=o(n),\qquad h(W)+r(W)>0,
$$
the same bound on $|C|/3^p$ throughout $W$ and different
actual and reference starting states. If the actual path
has common denominator $q$, one can use $Q=q$.
In particular one can mark a block repeated at a
positive lag with distinct actual starts when the word
between starts meets these period bounds.

## What it says

[[theory/g2_divergence/div/L13874_several_moving_intervals/_index|L13874]] bounds moving intervals in a threefold band.
[[theory/g2_divergence/L14345_parity_order_from_two_window_lengths/_index|L14345]] uses two disjoint copies under restrictions on
their source and height. Here a short period may have
large fluctuations within the period, and each mark
may use an unrelated comparison. In [[theory/g0_cycles/L15818_matching_paths_with_a_choice_of_clock/_index|L15818]] the comparison
is a second path with its own sizes and gains. Here its
place is taken by separate endpoint data on each mark.

## What it does not give

The [final examples in the proof](_proof.md) attain
the entire $k\log Q$ term. Allowing as many as $n$
short intervals can make (1) false even with $Q=1$.
It does not force any prescribed path to have a long
periodic stretch. A reference starting at the actual
site would give a zero difference and is excluded.

## Standing

Proved at tier 0. No independent verification is filed.

The statement and proof arose in joint work using GPT-6.3 Astra.
A separate reader using the same model examined the normalized
endpoint argument and its periodic specialization independently
of the writers and the card author. The card author derived the
argument here and is responsible for its final form.

**Dependency roles.** The
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
excludes a negative linear bound for the log product in
(1). The places are infinity, two and three in fixed
dimension. The library records the statement on printed
page 741 as claims checked. The theorem is used as stated.

## How to verify

Read the [proof](_proof.md). Check the opposite endpoint
choices for two and three and the numerator bound at
every rotation of a period. From the repository root run

```sh
uv run --no-sync python wiki/theory/g0_cycles/L15819_separate_references_for_marked_intervals/evidence/main.py
```

The [evidence page](evidence/_index.md) describes the checks.

## Roadmap

No mathematical obligation remains for this statement.
