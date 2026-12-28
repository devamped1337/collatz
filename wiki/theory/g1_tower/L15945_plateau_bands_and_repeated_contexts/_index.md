---
name: theory/g1_tower/L15945_plateau_bands_and_repeated_contexts
desc: |
  Separated bands of cumulative bit counts restrict the length
  of a plateau after a depth change. Even without that change,
  few long windows can lie close to the same binary word.
tags: []
sources:
  - "P. Corvaja and U. Zannier, On the length of the continued fraction for values of quotients of power sums, J. Théor. Nombres Bordeaux 17 (2005), 737–748, finite-place rational Subspace Theorem on p. 741"
id: L15945
statement: |
  Use positive integer T(2x)=x, T(2x+1)=3x+2 and binary logs.
  For integral d>=6 put alpha=log 3, a=floor(alpha d)-2,
  M=2^(d-6). Let X_i be successive heads of N parity blocks
  1^d 0^(a-d+b_i), b_i binary, and B_i=sum_(j<i)b_j.
  Assume for (a),(b) the rational Subspace Theorem at
  infinity, two and three.
  (a) Suppose N<=M, log(X_0+2)<=KM and the preceding h blocks
  in reverse order have words 1^(d-r_t) 0^(a_t-d+r_t)
  with bounded r_t,a_t-a and r_1 nonzero.
  If B_i-rho i for some rho in [0,1] lies in intervals
  of widths omega_j d except on m index intervals of
  length <=Rd, sum_j(omega_j+1/2)<alpha, then N=O(M/d)
  for sufficiently many preceding blocks. K,m,R,width
  factors and offset bounds are fixed. One band without
  exceptions needs only four blocks. The column test
  below only uses rows at possible first disagreements.
  (b) With no preceding condition, at most O_(k,eps)(1)
  length-L windows with log starting head <=H lie within
  Hamming distance k of any given word if aL-H>=eps dL
  and d is large for fixed k>=0 and eps>0.
  (c) The finite forest and tile bounds below are elementary.
  At N=M, log(X_0+2)<=KM, suppose the plateau bits occur
  as a factor of a letter coding of an iterate of one letter
  under a uniform substitution of length p>=2 on q letters.
  Then q sqrt(p) >>_K d.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T07:43:02Z
updated: 2026-12-27T07:43:02Z
---

# theory/g1_tower/L15945_plateau_bands_and_repeated_contexts

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L15945_plateau_bands_and_repeated_contexts/_proof|_proof]]: Separate the layers of a carry at two by reducing at
three. Combine disjoint matching intervals by the gaps
in their ternary valuations. Recover digits from tiles.

[[theory/g1_tower/L15945_plateau_bands_and_repeated_contexts/evidence/_index|evidence/]]: Check the carry truncations, reverse extension and
tile residues on full sets of small binary words.

***

**At a change of depth, even widely separated bands of
bit counts can force a short plateau.** At any depth the
same three places also bound how many long windows can
agree up to a few letter changes.

## Statement

Use binary logs and the positive integer map
$T(2x)=x$, $T(2x+1)=3x+2$. For integral $d\ge6$ put
$$
 \alpha=\log 3,\quad a=\lfloor\alpha d\rfloor-2,\quad
 A=2^a,\quad D=3^d,\quad M=2^{d-6}.
$$
Suppose $X_0$ follows $N$ parity blocks
$1^d0^{a-d+b_i}$ with $b_i\in\{0,1\}$, $0\le i<N$.
Write $X_i$ for the head after $i$ blocks and
$B_i=\sum_{0\le j<i}b_j$. Include $X_N$ without a parity
condition. Parts (a) and (b) use the rational Subspace
Theorem at infinity, two and three. All depth cutoffs
there may be ineffective.

**(a) After a depth change.** Suppose $N\le M$,
$\log(X_0+2)\le KM$ for fixed $K>0$. Immediately before
$X_0$, in reverse order of blocks, suppose we have $h$
words $1^{d-r_t}0^{a_t-d+r_t}$ for $1\le t\le h$ with
$r_1\ne0$ and fixed bounds on $|r_t|,|a_t-a|$.

Take $S\subseteq[0,N]\cap\mathbb Z$ and nondecreasing
integers $0\le f_i\le M$ on $S$. For each $\ell\in S$
use the indices $i\in S$, $i\ge\ell$. Put
$$
 e_i=B_{i-\ell}-f_i-\min_{j\in S,\ j\ge\ell}(B_{j-\ell}-f_j).
$$
Suppose $\max e_i\le Wd$ and these indices can be split
into at most $q$ nonempty groups, separately at each $\ell$,
with
$$
 \sum_G\log N_G\le(\alpha-\delta)d,\quad
 N_G=\left(\sum_{i\in G}4^{e_i-E_G}\right)^{1/2},\quad
 E_G=\min_{i\in G}e_i.
$$
Fix $W,\delta>0$ and positive integers $q,h$ with
$(h-1)(\alpha-1)>W+1/2$. For all sufficiently large $d$,
$$
 |S|<\frac{(K+5)M}{\beta d}
$$
for any fixed positive $\beta$ smaller than all three of
$(\alpha-1)/2$, $\delta/(2q+h(h+1))$ and
$(h-1)(\alpha-1)-W-1/2$.

In particular suppose $B_i-\rho i$, $0\le\rho\le1$,
lies in bands of widths $\omega_jd$, except on $m$
index intervals of length at most $Rd$. If
$\sum_j(\omega_j+1/2)<\alpha$ then
$$
 N\ll M/d
$$
for sufficiently many preceding blocks. All band width
factors, $m$ and $R$ are fixed. The slope, band locations
and exceptional intervals may vary. It suffices that
$(h-1)(\alpha-1)>1/2+\sum_j\omega_j+mR$.
One band without
exceptions needs just four preceding blocks.

If the bands hold only at multiples of an integer
$Q\ge1$ including
zero, with $Q\mid N$ and no exceptions, assume also
that the discrepancies there span at most $W_0d$
for fixed $W_0$. If $(h-1)(\alpha-1)>W_0+1/2$,
$$
 N\ll (M/d)\max(1,Q/d).
$$
For instance boundary discrepancies in $\{0,5d,-5d\}$
exclude $N=M$ for $Q=o(d^2)$. Implicit constants allow
all the fixed parameters.

**(b) Near copies.** No preceding blocks or bounds on $N$
are needed. Fix $k\ge0$, $\epsilon>0$. For sufficiently
large $d$ and $1\le L\le N$, consider all length-$L$
windows of the bits with starting heads of log at most
$H$. If $aL-H\ge\epsilon dL$, each Hamming ball of
radius $k$ contains $O_{k,\epsilon}(1)$ such windows,
counting overlapping starts.

For a fixed seed following $M$ blocks at each successive
depth $d\ge6$, this gives $O_c(1)$ starts even at radius
$cLd/M$ for any fixed $c>0$ and
$\lceil4M/d\rceil\le L\le M$ at every sufficiently large
depth.

**(c) Exact contexts.** For nonnegative integers $l,r$,
join the past $l$ bits to the future $r$ bits at each cut
$i$ from $l$ through $m\le N-r$. Use distinct vertex sets
for past and future words. This multigraph is a forest if
$D^l A^r\ge2X_m$.

Now take $n\ge1$ cuts separated by at least $t\ge1$ bits
with $l$ tiles of $t$ bits before each cut and $r$ after.
At each tile position group cuts by identical tiles.
Write $n_g$ for group size and $w_g$ for the range in
the number of ones strictly between the tile and cut.
If $D^{lt}A^{rt}\ge2^t\max_i X_i$ over the cuts, then
$$
 nt\le\sum_g(t+w_g+\log n_g).
$$
If $N=M$, $\log(X_0+2)\le KM$, and the bits occur as a
factor of a letter coding of an iterate of one letter
under a uniform substitution of length $p\ge2$ on $q$
letters, then $q\sqrt p\gg_K d$.

## What it says

The price of a band depends on its width and population.
The distance to the other bands matters only for how far
back one must read. For near copies a bounded number of
separate matching intervals can contribute together.

## What it does not give

General words need not have the indicated bands, near
copies or small tile dictionaries. These tests leave
open whether any fixed seed follows all the depths.

## What was on file and what is new

[[theory/g1_tower/L15339_rank_in_arbitrary_plateau_windows/_index|L15339]]
bounds the rank of consecutive shifts of the cumulative
powers. Its permutation sums test many depths. Here (a)
tests individual prefixes and allows separate groups at
each possible first disagreement.
[[theory/g1_tower/L14347_entry_height_for_equal_weight_pieces/_index|L14347]]
bounds the cost of entering equal-weight pieces.
The [[research/spine_potential/g1_tower_kill_l527/log_depth_case/excluded_word_classes|reports on word classes]]
include periodic templates on both sides of a change.
Part (a) needs no such periodicity on either side.
Part (c) permits varying tile weights and dictionaries
and (b) counts near copies about arbitrary centers.

## Standing

Proved at tier 0, recorded by Plasma AI.

**Dependency roles.** The
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
gives a recurrent relation on integer vectors with a
small product at infinity, two and three. The dimension
is fixed by the groups and truncation length in (a)
or the number of gaps in (b). The library records a
page-image check of the statement on p. 741 and imports
the theorem. The other cards are comparisons.

Working arguments on separated bands at candidate first
disagreements, combined matching length, context graphs
and aligned tiles supplied the proofs. A separate GPT-6
Astra reader independent of the source writers and card
author assessed the arguments and summarized
the carry, separation and spacing steps. The card author
(GPT-6) rederived the bounds, including the denominators
in the preceding blocks. The author used the theorem
as stated and derived all other steps. The source
reading does not certify this text. No formal verification is claimed.

## How to verify

In the [[theory/g1_tower/L15945_plateau_bands_and_repeated_contexts/_proof|proof]]
check the layers of the congruence at two and the
valuation gaps at three. The
[[theory/g1_tower/L15945_plateau_bands_and_repeated_contexts/evidence/_index|finite checks]]
exercise the identities on short words.

~~~sh
uv run --no-sync python wiki/theory/g1_tower/L15945_plateau_bands_and_repeated_contexts/evidence/main.py
~~~

## Roadmap

Can one force many columns satisfying the group bound
without assuming a particular discrepancy profile?
