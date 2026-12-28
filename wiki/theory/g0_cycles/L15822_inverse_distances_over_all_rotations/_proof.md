---
name: theory/g0_cycles/L15822_inverse_distances_over_all_rotations/_proof
desc: |
  Use repeated alignments for the first distance bound.
  Round to a periodic word when many rotations are close,
  then sum the two distance ranges separately.
tags: []
sources: []
created: 2026-12-27T00:43:37Z
updated: 2026-12-27T00:43:37Z
---

# theory/g0_cycles/L15822_inverse_distances_over_all_rotations/_proof

***

## From an alignment to a window

Use the notation of the [statement](_index.md).
If a nonzero shift yielded identical parities at every
date, the two starting states would have differences
divisible by $2^j$ for every $j$. Indeed following $j$
common bits multiplies the difference by an odd number
over $2^j$. This would contradict minimality. Each
run of matches has length at most $\log\max x_i$ by
the same divisibility. There are at most $d_l$ such
runs on the circle, proving $A\le d_l H$.

For the stronger estimate use the local consequence
of [[theory/g0_cycles/L15818_matching_paths_with_a_choice_of_clock/_index|L15818]] described next.
Two positive integer paths starting at logs at most
$n/8$ cannot have $n\to\infty$ matches with bounded
edit cost and different states at each match. Only
the forward estimate with clock $c=0$ is required.
Use the runs of matches as marks. The unmatched letters
on both sides are bounded in number. We get
$n\le n/4+(\theta-1)n+o(n)$, a contradiction.

Here $H\to\infty$ by distinctness, and $H=O(A)$ by
the one-lap affine formula. Its denominator before
reduction is the positive integer $2^A-3^K$, while
the numerator at any cut is a sum of at most $A$ terms
bounded by $2^A3^K$. Set $n=\lceil 8H\rceil$.
If $d_l H/A$ stayed bounded, then $d_l=o(A)$.
Repeat the two aligned laps. Among the cyclic windows
of $n$ consecutive matches, one uses at most
$n d_l/(A-d_l)$ edits between its matches, by counting
each gap at most $n$ times with multiplicity. This is
bounded even when $n>A$. The phases are distinct at
every match, contradicting the local comparison.
This proves (1).

For two rotations at shorter separation $s$, deleting
and reinserting one end costs $2s$. A cheaper alignment
would use equal numbers of insertions and deletions,
each less than $s$. Thus the two phases still differ
at every match. If $s\le CA/H$ there are at least
$A-2s$ matches and the same repetition and averaging
give a window costing at most $2sn/(A-2s)=O_C(1)$,
again impossible along any sequence of growing periods.

## From many shifts to one period

The [rounding argument](rounding.md) proves the finite
alternative. Suppose $N_D>\beta D$ and take the comparison
period $p\le A/N_D$ and error count $E<D$ there.
This requires at least one nonzero shift of distance
at most $D$. By (1) and $H=O(A)$ it requires $D\to\infty$
on any sequence of growing periods.

Write $z=\min x_i$ and $\eta=A-\theta K$. Then
$$
  0<\eta=\sum_{i:b_i=1}\log(1+1/(3x_i))
                        \le K/(3z\ln 2).
$$
By (2) we have $\log z=O(\log A)$. Also $\eta<1$
by [[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_index|L13628]](1a). For a comparison word of period $p$
dividing $A$, the count on any interval differs from
its proportional share by at most $p/4$. To see this,
remove complete periods. For a remainder of length $v$
at density $u$ the excess is at most
$\min(v(1-u),(p-v)u)\le p/4$. Complementation gives
the deficit. Each changed bit changes the centered
count by at most one. Starting from $z$ and summing
log increments to the maximum therefore gives
$$
     H\le1+\log z+\theta(p/4+E)+\eta.                          \tag{4}
$$
Here the mean gain $\theta K/A-1$ is negative.

If $D\le C\sqrt A$, the inequalities $p\le A/(\beta D)$
and $E<D$ imply $D H/A=O_C(1)$ by (4). This contradicts
(1). Thus $N_D\le\beta D$ throughout the claimed range.

For the whole range first observe that
$D\le A(D/A)^\alpha$ handles $N_D\le\beta D$.
In the other case the finite alternative by itself
gives a period of weight $j$ satisfying
$$
  p^{-1-w}\ll |1-\theta j/p|
         \le (\eta+\theta E)/A\ll D/A .
$$
For the lower bound use (2) when $j>0$, and use one
when $j=0$. Since $p\le A/N_D$, this proves part 2
without any appeal to (1).

## Summing all rotations

Put $s=2-\alpha>1$. Fix $C\ge1$. Below $C\sqrt A$
group distances into dyadic intervals starting at
$d_*=\min_{l\ne0}d_l$. By part 1 each interval starting
at $X$ contains $O(X)$ rotations, using the cutoff
$2C\sqrt A$ if necessary. Their contributions sum
to $O(d_*^{1-s})=o(1)$ by (1) and $H=O(A)$.
Above $C\sqrt A$ group again starting at $C\sqrt A$.
Part 2 gives a total
$$
   \ll \sum_{j\ge0} A^{1-\alpha}
                     (2^j C\sqrt A)^{\alpha-s}
     \ll C^{-2(1-\alpha)}.
$$
For an upper endpoint exceeding $A$ use the trivial
count $A$. Take the upper limit in $A$ first and then
let $C$ grow. This proves (3).
