---
name: theory/models_computation/tao_power_rate/L15345_rank_across_inverse_depths
desc: |
  A rank bound for independent inverse choices before and after
  a record. Only the first and last few labels need bounds. On
  one orbit a short recurrence after the record can force almost
  full rank across it, even with arbitrary dyadic past values.
tags: []
sources: []
id: L15345
statement: |
  Use T(2x)=x, T(2x+1)=3x+2, odd return S, duration H
  and units prime to six. All logs are binary, theta=log 3.
  At each depth d=0,...,N independently choose a unit u_d
  with S^d u_d=y for a unit y, allowing earlier visits.
  Set C_d=2^(d-H_d(u_d))u_d, F_d=2C_d-3C_(d+1).
  For W=log y sufficiently large take any positive integer
  m<=min(.234W,(theta N-W-6)/4.27). Require H_d<=5d/2+6
  only for d<=m or d>=N-m, allowing all shortest and all
  least normalized cost choices there. For every h by k
  Hankel matrix using the whole list the rational rank is
  at least min(h,k,m+1) for F and min(h,k,m+2) for C.
  There is a two-sided version at any permanent multiplier or
  value winner v of L15343. With L preceding and R following
  levels use W=log A(v), A the completed height, and
  m<=min(.01W,(theta L+R-W-6)/5.01). The same rank bounds
  hold with the label conditions of the card. On any fixed
  escaping orbit in each high [X,3X/2) with X integral there
  is a unit v such that, for L=ceil(log v), R=floor(log v),
  an order k<=3R/8 fit of the next R powers 2^(H_i(v)-i),
  0<=i<R, excludes order R-k across all L+R powers.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14166, L14098, L15343]
created: 2026-12-26T03:30:33Z
updated: 2026-12-26T05:02:01Z
---

# theory/models_computation/tao_power_rate/L15345_rank_across_inverse_depths

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15345_rank_across_inverse_depths/_proof|_proof]]: A recurrence propagates the two end bounds through the
interior. Complementary minors bound its coefficients, and
the two endpoint valuations act on the same scalar. A short
outgoing recurrence gives a further bound across the record.

[[theory/models_computation/tao_power_rate/L15345_rank_across_inverse_depths/evidence/_index|evidence/]]: Rational margins for the volume and divisibility estimates,
exact choices at target 127, finite boundaries for the height
and for removing the label constraint.

***

**A short recurrence across a record has to satisfy two
divisibilities at once. The choices at different inverse
depths may be made independently.**

## Statement

Use the shortcut map $T(2u)=u$, $T(2u+1)=3u+2$ on positive
integers, $g(x)=v_2(3x+1)$, odd return $Sx=(3x+1)/2^{g(x)}$
and $H_d(x)=\sum_{i<d}g(S^ix)$. Use units prime to six and
allow earlier visits. All logs are binary. Put
$\theta=\log 3$, $\rho=3/2$, $\beta=\log\rho$, $q=2/3$.

For a list of length $n$ use all positive shapes $h+k=n+1$
of the matrix with entry of index $i+j$ in row $i$, column
$j$, starting at zero. Rank is over the rationals. A fit of
order $m<n$ is a nonzero rational linear relation among the
$m+1$ columns on the $n-m$ available rows, including relations
with zero end coefficients. Each anti-diagonal uses **one**
choice throughout.

### A single terminal

For each $0\le d\le N$ choose any $u_d$ with $S^d u_d=y$ for
a unit $y$. Put
$$
 C_d=2^{d-H_d(u_d)}u_d,\qquad F_d=2C_d-3C_{d+1}\quad(d<N).
$$
For $W=\log y$ sufficiently large take any positive integer
$$
 m\le\min\left(.234W,\frac{\theta N-W-6}{4.27}\right).
$$
Require $H_d(u_d)\le5d/2+6$ only at $d\le m$ and $d\ge N-m$.
These positions may use any shortest source, the minimizer
of normalized cost $2^{-H_d(x)}x$, or other qualifying sources.
The interior is unrestricted. For every shape,
$$
 \begin{aligned}
  \operatorname{rank}H_{h,k}(F)&\ge\min(h,k,m+1),\\
  \operatorname{rank}H_{h,k}(C)&\ge\min(h,k,m+2).
 \end{aligned}                                                  \tag{1}
$$
Here $H_{h,k}$ denotes the Hankel matrix. The conclusion for
$C$ also applies to the unscaled normalized costs.

### On both sides of a record

Use $L,R\ge0$ integral with $N=L+R>0$. At a reference unit $v$
use the value or multiplier test of [[theory/models_computation/tao_power_rate/L15343_critical_records_in_every_escaping_component/_index|L15343]]. At
depth $n$ these compare $v$ to every $x$ with $S^d x=S^n v$,
$0\le d\le n$. Value requires $v<x$ except at $(v,n)$.
Multiplier requires $3^n2^{-H_n(v)}\ge3^d2^{-H_d(x)}$.
A permanent winner passes its test at all depths.

For $-L\le i\le R$ choose a unit $x_i$ with
$$
 S^{t_i-i}x_i=S^{t_i}v,\qquad t_i\ge\max(0,i),\qquad
 \ell_i=H_{t_i}(v)-H_{t_i-i}(x_i).
$$
Set
$$
 C_i=2^{\ell_i-i}x_i,\qquad G_i=2C_{i+1}-3C_i\quad(i<R).
$$
In this orientation (1) uses $G$ in place of $F$. With $R=0$
and $t_i=0$ these are the previous lists read backwards.

* **Finite.** Suppose $v$ passes either test at $n\ge R$,
  every $t_i\le n$, $W=\log v\to\infty$ and
  $\log(1+J)=o(W)$ for $J=\max_i t_i-R$. There is
  no size condition on $R$ or $n$ separately. Use
  $b\ge0$, $b=o(W)$, and
  $$
   1\le m\le\min\left(.234W,\frac{\theta L+R-W-b}{4.27}\right),
   \qquad \alpha=3/2.
  $$
* **Permanent.** Suppose $v$ is a permanent winner for
  either test. Let $B=A(v)=\lim_{n\to\infty}2^{H_n(v)}S^n v/3^n$
  and $W=\log B$. Allow arbitrary $t_i$. For fixed $b\ge0$
  and sufficiently large $W$ take
  $$
   1\le m\le\min\left(c W,\frac{\theta L+R-W-b}{\lambda}\right),
   \qquad \alpha=3/2-R/(2N).
  $$
  Use $(c,\lambda)=(.01,5.01)$, or $(.019,4.94)$ with
  the simple path bound of [[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_index|L14098]] and its inputs.
  In either version one may use $c=3/16$ along any sequence
  with $\log(1+\max_{R-m-1\le i\le R}t_i)=o(W)$.
  For just the difference bound it suffices to start this
  last condition at $R-m$.

In each case let $m$ be integral and require
$$
 \ell_i-i\ge-\alpha(R-i)-b
 \qquad(-L\le i\le-L+m\ \text{or}\ R-m\le i\le R).           \tag{2}
$$
Then (1) holds for all sufficiently large $W$. For the
versions with little-oh conditions this is along every
sequence satisfying them. Otherwise the bound is uniform
for fixed $b$.

These choices include the actual $S^i v$ for $i\ge0$,
shortest sources to any permitted target, and in the
permanent case every unit of largest label at its level,
using $b=6$. Cost minima to independently chosen targets
with $t_i\le R$ fit with $b=6$ in both versions. These
choices can be mixed. For $t_i\le R+J$ the finite test also
admits cost minima with $b=6+(1.5-\beta)J$ if $J=o(W)$.
The condition on $\log(1+J)$ alone still requires the
explicit label bounds. A permanent winner also qualifies
for the finite test whenever all chosen meeting times do.
By [[theory/models_computation/tao_power_rate/L15343_critical_records_in_every_escaping_component/_index|L15343]] every escaping component supplies a
permanent value winner in every sufficiently high band
$[X,3X/2)$ with $X$ integral.

### A true future and arbitrary past

Now use $x_i=S^iv$ for $i\ge0$ and permit **any dyadic
rationals** for $C_i$ at negative indices. For $i\ge0$,
$$
 C_i=2^{H_i(v)-i}S^iv,\qquad G_i=2^{H_i(v)-i}.
$$
Put $V=\log v$ and $D=\min(V,R,\theta L+R-V)$.
For $D\to\infty$ take
$$
 m=\lfloor40D/113\rfloor,\qquad M=\lfloor113m/40\rfloor .
$$
If $S^iv\ge v$ for $0\le i\le M$, then (1) holds eventually.
The same conclusion holds assuming instead $H_i(v)\le\theta i$
on these dates. In either case the bound for $G$ also has
$m+2$ in place of $m+1$.

For $L=\lceil V\rceil$, $R=\lfloor V\rfloor$ impose either
condition through $R$. For all sufficiently large $V$,
**every fit of order $1\le k\le3R/8$ on the outgoing
$R$ differences excludes a fit of order $R-k$ on all $L+R$
differences**. Thus both full lists have rank at least
$R-k+1$ up to the dimensions. This is sharp for $k=1$
with a free dyadic past. An outgoing fit of order $o(V)$
forces rank $V-o(V)$ in the most nearly square shapes.
Without assuming a short outgoing fit, both lists have rank at least
$\lfloor3R/8\rfloor+2$ up to the dimensions.

On any one escaping orbit one can make this comparison
inside the orbit in every sufficiently high integer band
$[X,3X/2)$. The past then comes from the same orbit.
The outgoing and joined $G$ lists are sections of the powers
$2^{H_i-i}$ up to a common scalar.

### Other lengths and a shortcut consequence

Here is the general form for a true future. Keep dyadic past
entries, let all $C_i$ on the right be positive integers,
$V=\log C_0$ and $G_i=2C_{i+1}-3C_i$. Take $m\to\infty$.
In one row of the table require
$$
 M=\lfloor(2+w)m\rfloor\le R,\quad V\ge P_* m,\quad
              \theta L+R-V\ge B_*m.
$$

| $w$ | $P_*$ | $B_*$ |
|---:|---:|---:|
| $33/40$ | $113/40$ | $113/40$ |
| $2/3$ | $8/3$ | $2.96$ |
| $2$ | $100/41$ | $2.57$ |

Suppose $G_0,\ldots,G_{M-1}$ are nondecreasing powers
with nonnegative integer exponents of one prime and
$G_i\le F\rho^i$ there for fixed $F\ge1$. Both full lists
then have rank at least $\min(h,k,m+2)$ in every shape,
eventually. Fixed additive losses in the two lower bounds
and in $M$ are harmless.

In particular for a positive integer $x$, set
$V=\log(4x+1)$ and take $R\ge2.054V$ shortcut steps. If
$T^i x\ge x$ for $0\le i\le 4\lfloor .41V\rfloor$,
the list of the first $R$ powers $3^{E_i}$, counting even
departures before $i$, has rank at least
$\min(h,k,\lfloor .41V\rfloor+2)$ for sufficiently large $x$.

## What it says

The combination $\theta L+R$ can pass the height threshold
even when neither summand does. For example $L=R=\lfloor V/2\rfloor$
in the true future result eventually excludes order
$\lfloor .103V\rfloor$ across the record. The coefficient
of each length in the threshold is necessary in the finite
problem. All ones in the gaps give rank one for the differences
with $\theta L+R-W$ bounded and both finite tests passing.

Mixed choices need a joint argument. At $y=127$ take the
depths zero through seven. For all least-cost choices and for
all shortest choices (breaking ties by the smaller start)
the two four-square determinants on $F$ are respectively
$-13/2^{24}$ and $-539/2^{24}$. Changing just depth two
in the first list to the shortest choice drops rank to three.

## What it does not give

There is no upper bound here contradicting the required ranks.
The incoming condition cannot simply be deleted when $R=0$.
At every unit terminal there are arbitrarily long compatible
inverse histories whose differences are constant. The first
inverse gap can be very large. Nor does a single nonzero minor
give a claim about the leading square of that size.

## What was on file and what is new

[[theory/g2_divergence/L14368_even_counts_and_hankel_rank/_index|L14368]] uses complementary minors for a forward
shortcut trajectory. [[theory/g2_divergence/L15340_rank_at_a_first_peak/_index|L15340]] estimates rank at a
first peak and [[theory/g1_tower/L15339_rank_in_arbitrary_plateau_windows/_index|L15339]] studies a different sampling
of the forward data. [[theory/models_computation/tao_power_rate/L14166_duration_of_an_optimal_inverse_path/_index|L14166]] controls the duration
of an inverse optimum. [[theory/models_computation/tao_power_rate/L13828_adjacent_inverse_maxima/_index|L13828]] and [[theory/models_computation/tao_power_rate/L15344_label_records_and_direct_returns/_index|L15344]]
study successive choices of inverse sources. On the block
pattern of L15339, its exact rank formula also applies to
both lists of the true future. The rank
comparison here admits independent choices, relates both
sides of a record and forces an extra column for costs in (1).
It gives an alternative for the outgoing and combined ranks
on one escaping orbit. The open problem in [[theory/spine_potential/L529_no_divergent_orbit/_index|L529]] remains.

**The search behind "new".** On 2026-12-26 the ledger,
theory, inverse history research pages, papers, library
and pending changes were searched for minimum rank, Hankel
matrices, inverse costs, optimum segments, divisibility and
record levels. A pending matrix of minima at a single depth
uses different entries. The comparison concerns this corpus
and makes no assertion of outside priority.

## Standing

Recorded at tier 0. Astra researchers proposed the inverse
rank argument, the two end conditions, the extra column and
the true future comparison. Other Astra readers developed the
projection argument, the estimates on several circles,
the extension to long right sides and the sharp example
at order one. The card author combined the proofs, checked
the margins and adapted the rational calculations.
Separate Astra readers examined the component arguments
independently of their writers and the card author. No
independent verification record is filed here.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L15343_critical_records_in_every_escaping_component/_proof|L15343]] supplies occupation,
completed heights and the permanent comparisons.
[[theory/models_computation/tao_power_rate/L14166_duration_of_an_optimal_inverse_path/_proof|L14166]] gives the duration bound and its interval
form for including the cost minima. The optional stronger
occupation exponent uses [[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_index|L14098]], including its
finite-place rational Subspace Theorem input and three
integer vector checks.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15345_rank_across_inverse_depths/_proof|proof]] keep the number of rows fixed when
minimizing degree, check both prime valuations on one sum,
and distinguish a terminal cost from a fitted difference.
The [[theory/models_computation/tao_power_rate/L15345_rank_across_inverse_depths/evidence/_index|finite checks]]
verify the numerical margins and the small inverse examples.

## Roadmap

What upper bounds on the ranks of **these same lists** follow
from the arithmetic of a putative escape? Can one control
the spread of the normalized phases on the final levels
without a bound on their meeting times?
