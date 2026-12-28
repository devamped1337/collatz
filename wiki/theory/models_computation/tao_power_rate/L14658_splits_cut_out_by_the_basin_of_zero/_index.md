---
name: theory/models_computation/tao_power_rate/L14658_splits_cut_out_by_the_basin_of_zero
desc: |
  A split of a finite list of affine maps has positive weight
  exactly when some element of Z[1/3] sends one side of the
  split, and no index of the other side, to a path that reaches
  zero. One rational number then certifies positivity. No
  procedure that certifies weight zero for every list is given.
tags: []
sources: []
id: L14658
statement: |
  Use the shortcut T on Z[1/3] with parity from the reduced
  numerator, the group G of maps alpha(u)=3^a u+I, a in Z,
  I in Z[1/3], and the attainable splits and weights w_A of
  L14563. Let B be the set of x in Z[1/3] with T^t x=0 for
  some t>=0.
  (a) A nonzero x in Z[1/3] is in B iff x is minus the sum
  over r=1,...,J of 2^(t_r)/3^r for some J>=1 and integers
  0<=t_1<...<t_J. The t_r are then the dates of the odd
  sites of x, 3^J is its reduced denominator, and it first
  reaches 0 at date t_J+1.
  (b) Let alpha_1,...,alpha_s, s>=2, be distinct maps in G
  and let A,A^c be a split of the indices. Then w_A>0 iff
  there is u in Z[1/3] for which the set of i with
  alpha_i(u) in B is A or A^c.
  (c) Suppose the classes at the prefix 0<=r<2^N are exactly
  A and A^c, with remaining maps v->3^p v+C on A and
  v->3^q v+K on A^c. For all sufficiently large integers D
  the numbers h=(C+1)/3^p-(2/3)^D/2^p and
  k=(K+1)/3^q-(2/3)^D/2^q differ, and u=r-2^N min(h,k)
  has the property in (b).
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14401, L14561, L14563]
created: 2026-12-24T11:11:23Z
updated: 2026-12-26T06:14:10Z
---

# theory/models_computation/tao_power_rate/L14658_splits_cut_out_by_the_basin_of_zero

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14658_splits_cut_out_by_the_basin_of_zero/_proof|_proof]]: Iterating the map to zero gives the elements of the basin and
the largest one of each denominator. Two remaining maps are
separated by an extremal point. Along the bits of a separating
point the counts of one side stop and the others grow
linearly, which leaves weight for the wanted split.

[[theory/models_computation/tao_power_rate/L14658_splits_cut_out_by_the_basin_of_zero/evidence/_index|evidence/]]: Exact checks of the closed form for the elements that reach
zero and of the point constructed from a prefix. On six lists
the splits cut out by a grid of points are the splits found
by enumerating prefixes.

***

**The splits of positive weight are the patterns that one set of
rationals, the elements of $\mathbb Z[1/3]$ that reach zero, cuts
out of a list of affine maps.**

## Statement

On $\mathbb Z[1/3]$ take the parity of the reduced numerator and
use $T(x)=x/2$ on evens, $T(x)=(3x+1)/2$ on odds. Let $G$ be the
group of maps $\alpha(u)=3^au+I$ with $a\in\mathbb Z$ and
$I\in\mathbb Z[1/3]$. For a finite list of distinct maps in $G$
take the attainable splits and the weights $w_A$ of
[[theory/models_computation/tao_power_rate/L14563_a_measure_of_splits_on_the_affine_group/_index|L14563]].
Put
$$
 B=\{x\in\mathbb Z[1/3]:\ T^tx=0\text{ for some }t\ge0\}.
$$

* **(a)** A nonzero $x\in\mathbb Z[1/3]$ is in $B$ if and only if
  $x=-\sum_{r=1}^J2^{t_r}/3^r$ for some $J\ge1$ and integers
  $0\le t_1<\cdots<t_J$. The $t_r$ are then the dates of the odd
  sites of $x$, its reduced denominator is $3^J$, and it first
  reaches $0$ at date $t_J+1$.
* **(b)** Let $\alpha_1,\ldots,\alpha_s$, $s\ge2$, be distinct
  maps in $G$ and let $A,A^c$ be a split of the indices. Then
  $w_A>0$ if and only if there is $u\in\mathbb Z[1/3]$ for which
  the set $\{i:\alpha_i(u)\in B\}$ is $A$ or $A^c$.
* **(c)** Suppose the classes at the prefix $0\le r<2^N$ are
  exactly $A$ and $A^c$, with remaining maps $v\mapsto3^pv+C$ on
  $A$ and $v\mapsto3^qv+K$ on $A^c$. For all sufficiently large
  integers $D$ the numbers $h=(C+1)/3^p-(2/3)^D/2^p$ and
  $k=(K+1)/3^q-(2/3)^D/2^q$ differ, and $u=r-2^N\min(h,k)$ has
  the property in (b).

## What it says

A split is attainable when, after some finite string of low bits,
all paths of $A$ have coalesced to one path and all paths of $A^c$
to another. By [[theory/models_computation/tao_power_rate/L14561_the_last_two_groups_of_affine_starts/_index|L14561]]
and L14563 these are the splits of positive weight. That
definition asks for coalescence inside each side. Clause (b) asks
for none: it looks at each image $\alpha_i(u)$ alone and asks
whether it reaches zero.

This question is decided in finitely many steps. A path in
$\mathbb Z[1/3]$ reaches an integer, and a nonzero integer never
reaches $0$. So one rational $u$ is a finite certificate that a
split has positive weight, and it can be checked without following
any two paths together. Clause (c) computes a certificate from a
prefix. In the other direction the proof extends the low bits of
$u$ to a prefix that realizes the split. By (a) the candidates for
the image of one index are given by a formula, so a search can run
over points as well as over prefixes.

The criterion can be put as a statement about one function. Let
$z$ be the indicator of $B$, which satisfies $z(Tx)=z(x)$ on
$\mathbb Z[1/3]$. Then $w_A=0$ if and only if
$$
 \prod_{i\in A,\ j\in A^c}\bigl(z(\alpha_i(u))-z(\alpha_j(u))\bigr)=0
 \qquad\text{for every }u\in\mathbb Z[1/3].
$$

Points that isolate one index are on file. In a list of integer maps
with $a_i\ge0$ the proof of
[[theory/models_computation/tao_power_rate/L14562_independence_of_affine_sections/_index|L14562]]
isolates the index for which $(I_i+1)/3^{a_i}$ is least, with a tie
going to the smaller exponent. The page on
[[research/g2_divergence/observing_escape|observing escape]]
isolates any index $q$ of least exponent, by the point
$u=-I_q/3^{a_q}-2^D/3^{a_q+1}$ for large $D$. In the list
$u+5,\ 3u-7,\ 9u+100$ the first method gives the second index and the
second method gives the first.

That page also shows, under the Subspace Theorem, that $w_A$ is a
factor of the limiting scaled probability that the two groups of
paths of such a list, split at $A$, meet at an odd site with unequal
first dates. The other factors are positive. By (b) this limit is
positive exactly when a point $u$ for $A$ exists.

## What it does not give

It gives no procedure that certifies weight zero for every list:
the search for $u$ then runs forever. Two lists with a split of
weight zero are in
[[theory/models_computation/tao_power_rate/L14659_two_triples_with_a_split_of_weight_zero/_index|L14659]].
There is no explicit lower bound here for a positive weight in
terms of $u$.

The nonzero elements of $B$ are negative and are not integers. So
the points $u$ say nothing about which positive integers reach 1.
The weights depend on fair bits only.

## What was on file and what is new

L14561 defines attainable splits by prefixes and proves that they
are the splits of positive weight. The proof of L14562 finds, for
each $b\ge1$, the largest rational of denominator $3^b$ that
reaches zero. It uses a point at which exactly one image of a list
reaches zero to isolate that index. L14563 repeats this on $G$. The
page on [[research/g2_divergence/observing_escape|observing escape]]
takes another such point and proves for lists of integer maps with
$a_i\ge0$ that every index of least exponent can be isolated.

Clause (a) is the case of finitely many odd steps of a published
formula. [[../library/bernstein_1994_noniterative_2adic/_index|Bernstein's expansion]]
writes a 2-adic integer with odd dates $t_1<t_2<\cdots$ as
$-\sum_r2^{t_r}/3^r$, and the proof of
[[theory/models_computation/L5120_short_block_integer_rigidity/_index|L5120]]
uses the same formula. One direction of the finite case is in the
proof of
[[theory/g0_cycles/L14507_rational_cycles_with_a_prescribed_numerator/_index|L14507]]
and in the paper's proof on changing the numerator of a word
(`paper/parts/p05_non_reaching_orbits/cycles.tex`): the rational
$-N(w)/3^k$, for a word $w$ of length $n$ with $k$ odd letters and
numerator $N(w)$, has word $w$ and reaches zero at step $n$. The
proof here derives the finite case directly.

New here: the equivalence (b) for every split, on $G$. Its content is
the step from a point to a prefix. That step is on file for one
isolated index, at the special points just described. The proof here
starts from an arbitrary point and extends the comparison of counts
and distances of L14562 from one index to a whole side.

The step from a prefix to a point is a short consequence of what is
on file. The proof of L14563 constructs, for any list in $G$, a point
at which exactly one image reaches zero. Clause (c) writes this point
out for the two remaining maps and carries it back through the
prefix. It is stated because it makes the certificate explicit.

**The search behind "new".** Run on 2026-12-24 over the ledger
`wiki/lemmas.md` through L15049, the pages under `wiki/theory` and
`wiki/research`, the library's cards and the paper's parts, for the strings
"attainable split", "singleton split", "weight zero",
"positive weight", "cut out", "preimage of zero",
"preimages of zero", "reach zero", "reaches zero", "reaching zero",
"reach 0", "reaches 0", "basin of zero", "Z[1/3]", "least exponent",
"minimum exponent" and "2^(t_r)". The cards and proof pages of
L14561, L14562 and L14563 were read in full, with the statements of
L14558, L14559, L14560, L14564 and L14565, the theorems of the
paper's section on several tracks
(`paper/parts/p02_two_starts/several_tracks.tex`) on the last split
and on isolating one start, and the pages on the
[[research/basin_section_rigidity/kernel_geometry|metric of disagreement]]
and on [[research/g2_divergence/observing_escape|observing escape]].
The search found the results above and no criterion by points for an
arbitrary split. No search of the literature outside the repository
was made.

## Standing

Proved, tier 0, recorded by the card's author. No review under
`docs/verification.md` is filed. All inputs are at tier 0. No clause
uses the Subspace Theorem or another cited theorem. Every session
named below is a session of Claude Opus (versions 5.5 and 5.6).

- **The source.** The statement of (b) and the argument for it come
  from a working text on the weights of splits.
- **Its reader.** A second reader, a separate session in a fresh
  context, read the working text with the charge to refute it.
- **Derived for the card.** The card's author, a separate session
  that took no part in the working text or in its check, derived
  every step of the proof for the page, extended it from integer
  maps to $G$, and added the explicit point of (c).
- **Read again before filing.** A further separate session in a
  fresh context rederived each step of the proof page and ran the
  evidence program. That reading is not a review under
  `docs/verification.md` and confers no tier.
- **Read once, not derived.** The clauses of L14561, L14563 and
  L14401 that the proof uses were read and are used as stated. The
  proofs behind them were not derived again, among them the bound
  of L14181 for three paths, on which the weights rest.
- **Independence.** Every reader is a language model in its own
  context, and none is a human reader. The writer of the working
  text, its reader, the card's author and the later reader are one
  model family in separate contexts.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14561_the_last_two_groups_of_affine_starts/_index|L14561]]
supplies the definition of an attainable split and the formula for
the remaining maps after a prefix.
[[theory/models_computation/tao_power_rate/L14563_a_measure_of_splits_on_the_affine_group/_index|L14563]]
supplies the weights on $G$, the fact that they are positive
exactly at attainable splits, the formula for a distance as a sum
of weights, and, from its proof, the time at which all maps of a
list have integral coefficients.
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]]
supplies, from Section 1 of its proof, the bound for the excess of
a distance over the difference of the exponents. Its label law,
which rests on the Subspace Theorem, is not used.

## How to verify

In the [proof](_proof.md) check the bound for the elements of $B$
of a given denominator, the claim that the counts on the two sides
separate linearly along the bits of $u$, and the bound for the
weight of the other splits. The
[[theory/models_computation/tao_power_rate/L14658_splits_cut_out_by_the_basin_of_zero/evidence/_index|evidence program]]
checks (a) and (c) on finite ranges and compares the two sides of
(b) on six lists.

## Roadmap

[[theory/models_computation/tao_power_rate/L15333_deciding_singleton_splits/_index|L15333 (tier 0)]]
decides whether a singleton split has weight zero at any list size.
[[theory/models_computation/tao_power_rate/L15334_deciding_splits_through_five_maps/_index|L15334 (tier 0)]]
decides all splits through five maps. Find such a procedure for
arbitrary splits. Questions on the shape of failed splits appear in
[[theory/models_computation/tao_power_rate/L14659_two_triples_with_a_split_of_weight_zero/_index|L14659]].
A bound for the size of a certificate $u$ in terms of the list
would settle the decision problem.
