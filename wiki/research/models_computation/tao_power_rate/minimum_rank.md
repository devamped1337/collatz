---
name: research/models_computation/tao_power_rate/minimum_rank
title: Rank at one depth on an escaping orbit
desc: |
  At a single depth an escaping orbit gives linearly many singular
  values at least one half after scaling each minimum row and
  clipping it at one. The count of late endpoints separates escape,
  entry into an extra cycle and visits to one.
tags: []
sources: []
created: 2026-12-24T08:33:00Z
updated: 2026-12-24T08:33:00Z
---

# Rank at one depth on an escaping orbit

***

Use the [[research/models_computation/tao_power_rate/minimum_increments|minimum rows and first visit weights]]
$A_{n,m}(z,y)$ and $F_q(z)$ with $m=\lceil n^{2/3}\rceil$.
The row sums $1/x$ over odd $0<x<4^n$ with minimum $z$,
endpoint $y$ and excess $D_n(x)\ge m$ at odd depth $n$.
Write $S$ for odd return. Put
$$
 H=\lfloor n/128\rfloor,\qquad
 B_n(z,y)=\min(1,z A_{n,m}(z,y)/b)
$$
for odd $1<z\le 2^H$ prime to three and odd $y>1$.
Here $b>0$ is an absolute constant chosen below. Only finitely
many columns are nonzero.

If one positive orbit escapes, then for every sufficiently
large $n$ the matrix $B_n$ has at least $c n$ singular values
at least $1/2$, for an absolute $c>0$. The same holds on
replacing the clipped entries by $[z A_{n,m}(z,y)>t]$ at any
common threshold $0\le t\le b$. The proof uses the same rows
and columns for every such threshold.

## First visits near the start

Suppose $S^i z\ge z$ for $0\le i\le n$. For $0\le q\le H$
let $W_{n,q}(z)$ be the contribution to $A_{n,m}(z,S^{n-q}z)$
from starts first visiting $z$ at odd depth $q$. Uniformly
for these rows and all large $n$,
$$
 0\le F_q(z)-W_{n,q}(z)\le 2^{-n/32}/z.                       \tag{1}
$$
Indeed $F_q(z)$ uses every first visit from above, including
the empty one for $q=0$. A visit of duration $h=G_q(x)\le n/8$
has $x\le 2^h z/3^q<4^n$. All departures on the suffix from
$z$ are at least three. Multiplying their step ratios gives
$$
 D_{n-q}(z)\ge (2-\log_2(10/3))(n-q)+\log_2(S^{n-q}z/z).
$$
Adding $2q-h$ gives more than $m$ for large $n$.

For longer visits the same product bound on the prefix gives
$1/x\le (10/3)^q 2^{-h}/z$. Each word of $q$ positive gaps
gives at most one start by inversion from $z$. Hence the
discarded weight times $z$ is at most
$$
 2^{-n/16}\left(\frac{10}3\sum_{g\ge1}2^{-g/2}\right)^q
 \le 2^{-n/16+4H}\le 2^{-n/32}.
$$
This proves (1). Choose $b>0$ so that $F_q(z)\ge 2b/z$ for
all odd units $z>1$ and $q\ge0$, using the
[[research/models_computation/tao_power_rate/minimum_increments|uniform strict arrival lower bound in the proof of (7)]].
Thus $B_n(z,S^{n-q}z)=1$ throughout this range, even when
several first visit depths contribute to the same endpoint.
On an escaping orbit the endpoint fixes $q$ by injectivity,
so (1) estimates the entire entry before clipping.

## Counting late endpoints

For any positive odd start $x$ put $z_n=\min_{0\le i\le n}S^i(Sx)$.
This is prime to three. Count the distinct columns with
$B_n(z_n,y)=1$ among
$$
                 y=S^{n-q}z_n,\qquad 0\le q\le H,
$$
taking the count to be zero if the row is absent. For all
sufficiently large $n$ the count is

- zero if $x$ reaches one,
- the number of odd sites on the eventual cycle if $x$ enters
  a cycle missing one,
- $H+1$ if $x$ escapes.

Indeed $z_n$ stabilizes at the least site on the odd orbit
from $Sx$. If this exceeds one, its row is eventually present
and (1) fills all the specified columns. The late interval
eventually covers a whole lap in the periodic case. Without a
repeat the sites are distinct and leave every finite set.

## Selecting the minor

Write $x_i=S^i x_0$ on one escaping orbit, starting after
an odd return so that all sites are prime to three. Let
$i_0$ minimize $x_i$ over $i\ge0$ and recursively let $i_{j+1}$
minimize it over $i>i_j$. These indices are unique. With
$u_j=x_{i_j}$ we have
$$
             u_j<u_{j+1}\le S u_j\le (5/3)u_j .
$$
Consequently the first $H$ minima all lie below $2^H$ for
large $n$, since $u_0$ is fixed. Each supplies a row as in (1).

Group the indices $i_j$ of these $H$ minima by
$\lfloor i_j/H\rfloor$. Retain the most populated residue
class of group numbers modulo $\lceil n/H\rceil+2$, counting
population by minima. This keeps $r\gg n$ minima. Indices in
one group differ by less than $H$, while indices in different
retained groups differ by more than $n$.

Take the rows $u_j$ and columns $S^n u_j$ for the retained
indices, both in increasing index order. A nonzero entry
in row $u_j$ must end among $x_{i_j},\ldots,x_{i_j+n}$,
since a contributing path visits $u_j$. Thus different groups
give zero off the diagonal blocks. Within a group the column
$S^n u_k$ is impossible for $i_k>i_j$. For $i_k\le i_j$ it
has entry one by (1) with $q=i_j-i_k$. These conclusions also
hold for the threshold matrices.

Each diagonal block is lower triangular with ones on and below
the diagonal. Its inverse is the identity minus the lower shift,
of operator norm at most two. Hence the minor has least singular
value at least $1/2$. On vectors supported on the selected
columns, restoring all rows can only increase the output norm.
This proves the singular value bound.

In particular every approximation of rank at most $r/2$ has
squared Frobenius error at least $r/8$, by restricting to its
kernel on the selected columns. An upper bound of $o(n)$ for
that error at rank $o(n)$ along any subsequence would exclude
escape. The absolute sums of the original weights give little
control here since a row of weight $1/z$ already reaches the
clipping scale. The missing estimate must control many such
rows simultaneously. Extra cycles would still require a
separate argument.

## Removing finite transients

For an exact criterion fix $Z$ first, retain only rows through
$Z$ and delete every column in
$$
         \bigcup_{z\ \mathrm{retained}}\{S^jz:0\le j\le H\}.
$$
If no orbit escapes, for each fixed $Z$ the matrix is eventually
zero. Indeed the forward set from each retained row is finite,
and it contains every possible endpoint of that row.

Otherwise take all the suffix minima $u_j\le Z$ on the chosen
escaping orbit. Their index differences are eventually at most
$H$ for fixed $Z$. The columns $S^n u_j$ survive deletion.
In fact for each retained row meeting the orbit there is a fixed
first contact, after which its forward indices on the orbit
differ from its own by a constant. Since $n-H$ tends to infinity,
none of its first $H+1$ sites can be one of these columns for
large $n$. Only finitely many rows need consideration.

This gives one triangular block with all singular values at
least $1/2$. Its size is at least
$\log_{3/2}((Z+1)/(u_0+1))$ for $Z\ge u_0$, since
$u_{j+1}+1\le(3/2)(u_j+1)$. The same argument works for
every threshold considered above. The depth needed for
this conclusion can depend on $Z$.
