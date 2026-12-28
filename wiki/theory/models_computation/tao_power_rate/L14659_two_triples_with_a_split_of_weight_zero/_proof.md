---
name: theory/models_computation/tao_power_rate/L14659_two_triples_with_a_split_of_weight_zero/_proof
desc: |
  One step of the first triple merges the middle path by parity.
  An odd step returns the second triple to its own shape and an
  even step leads to the first. Two classes that stay distinct
  do so on an uncountable set of inputs.
tags: []
sources: []
created: 2026-12-24T11:12:42Z
updated: 2026-12-24T11:12:42Z
---

# theory/models_computation/tao_power_rate/L14659_two_triples_with_a_split_of_weight_zero/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L14659_two_triples_with_a_split_of_weight_zero/_index|L14659]].
The proof uses
[[theory/models_computation/tao_power_rate/L14561_the_last_two_groups_of_affine_starts/_index|L14561]]
for the remaining maps and the weights, and
[[theory/models_computation/tao_power_rate/L14558_coalescence_metric_on_affine_maps/_index|L14558]]
for the limit of the mean count gap. The adjusted count of a map of exponent $a$ at
date $j$ is $a$ plus the number of odd sites before $j$. The maps
$T$ and the counts are used on the 2-adic integers $\mathbb Z_2$ by
the same formulas. Once two paths have coalesced they agree at all
later dates.

## 1. The two triples

Let $v\in\mathbb Z_2$.

**The triple $v,F(v),F^2(v)$.** The adjusted counts start at
$0,1,2$.

* If $v$ is odd, $3v+1$ is even and $T(3v+1)=(3v+1)/2=T(v)$. Both
  adjusted counts are $1$ at date 1. So $F(v)$ coalesces with $v$.
  Here $9v+4$ is odd and its count is $3$.
* If $v$ is even, $3v+1$ is odd and
  $T(3v+1)=(9v+4)/2=T(9v+4)$. Both counts are $2$. So $F(v)$
  coalesces with $F^2(v)$. The count of $v$ is $0$.

At date 0 the counts differ, so nothing has coalesced. At date 1
exactly two classes remain.

**The triple $v,H(v),H^2(v)$.** The adjusted counts start at
$0,1,2$.

* If $v$ is odd, $3v+2$ and $9v+8$ are odd. With $y=T(v)=(3v+1)/2$,
  $$
   T(3v+2)=\frac{9v+7}2=3y+2,\qquad T(9v+8)=\frac{27v+25}2=9y+8 .
  $$
  So the triple at date 1 is $y,H(y),H^2(y)$. The three counts have
  grown by one and still differ by $1$ and $2$.
* If $v$ is even, all three sites are even. With $y=v/2$ the sites at
  date 1 are $y,\ 3y+1,\ 9y+4$, with counts $0,1,2$. This is the first
  triple at $y$.

For $v$ odd, $y+1=3(v+1)/2$, so $\nu_2(y+1)=\nu_2(v+1)-1$ if
$v\ne-1$. So for $v\ne-1$ the triple makes $\nu=\nu_2(v+1)$ odd
steps, then one even step, and is then the first triple, at date
$\nu+1$. The counts of the three paths are distinct through this
date. At date $\nu+2$ the middle path coalesces with exactly one of
the others. At $v=-1$ all steps are odd, all sites are $-1$, and the
counts differ at every date. This proves (a).

## 2. The splits

A partition by coalescence at date $m$ depends on $v$ modulo $2^m$
only (L14561). By (a), for the first triple the prefix of length 0
has three classes, and at every later date the middle map is in a
class with a neighbor. For the second triple the same holds at every
$v\ne-1$ from date $\nu_2(v+1)+2$ on, and before that date there are
three classes. At $v=-1$ there are three classes at every date. So
no prefix gives the partition with the middle map alone and the
other two together. This split is not attainable, and by L14561 its
weight is zero.

Now let a finite list contain $M,FM,F^2M$ for a map $M$ in the
statement, and let a split of the list separate $FM$ from both
others. At an input $v$ the three paths are those of the first
triple at $M(v)$, with all adjusted counts increased by the exponent
of $M$. So they coalesce at the same dates. If a prefix had exactly
the two classes of the split, its restriction to the three maps
would isolate the middle one, which does not occur. So the split is
not attainable. The argument for $H$ is the same. This proves (b).

For the residues named on the card, let $N\ge1$. By (a) an integer
$v\ne-1$ has three classes at date $N$ if and only if
$\nu_2(v+1)+2>N$, that is $v\equiv-1\pmod{2^{N-1}}$. These are the
two residues $-1$ and $2^{N-1}-1$ modulo $2^N$, and $v=-1$ belongs
to the first.

## 3. The identities

Let $v\ge1$. All sites of the paths from $v,3v+1,9v+4$ and from
$v,3v+2,9v+8$ are positive integers, and $f$ is constant along each
path. By (a) the path of $3v+1$ meets that of $v$ or that of $9v+4$,
and since $v\ne-1$ the path of $3v+2$ meets that of $v$ or that of
$9v+8$. So $f$ takes the same value at the two starts, and one
factor vanishes. This proves (c).

## 4. Countably many uncrossed inputs

Suppose $w_A>0$. By L14561 some prefix $r$ of length $N$ has exactly
the classes $A$ and $A^c$. Let $\beta\ne\beta'$ be the two remaining
maps. At $v=r+2^Nx$ with $x\in\mathbb Z_2$ no index of $A$ has
coalesced with one of $A^c$ by date $N$, and one does so later if and
only if $\beta(x)$ and $\beta'(x)$ coalesce. It remains to show that
the set of $x$ at which $\beta$ and $\beta'$ never coalesce is
uncountable.

Call a finite string of low bits of $x$ *live* if the two paths have
not coalesced at its end, that is, if the remaining maps are distinct.
The empty string is live. Let a string be live, with distinct
remaining maps $\delta,\delta'$, and suppose that for every $n\ge0$ at
most one of its extensions by $n$ bits is live. After $n$ further
fair bits the count gap is zero off the live extension, and on it at
most $c+n$ in absolute value, where $c$ is the gap at the string. So
the mean absolute gap is at most $2^{-n}(c+n)$, which tends to zero.
By L14558 (d), after its change of variable from the pair
$\delta,\delta'$ to the pair of $L$, this mean tends to the distance
of $\delta$ and $\delta'$, which is at least one. This is a
contradiction. So every live string has two different live extensions
of one length.

Choose two such extensions of the empty string, then two of each of
these, and so on. Every infinite sequence of choices gives an $x$ all
of whose initial strings are live, since an initial string of a live
string is live. Different sequences give different $x$. So there are
uncountably many $x$ at which $\beta$ and $\beta'$ never coalesce,
and as many uncrossed $v=r+2^Nx$. This proves the first assertion of
(d). The other two follow from Section 1, which holds for every
$v\in\mathbb Z_2$: the first triple is crossed at date 1 at every
$v$, and the second at a finite date exactly when $v\ne-1$. No date
crosses every residue of the second triple, since the residue $-1$
has three classes at every date.
