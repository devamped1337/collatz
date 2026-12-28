---
name: theory/models_computation/tao_power_rate/L16118_conditional_low_rows
desc: |
  Conditional on two neighbors remaining separate, locate
  the lower-count class at all finer binary depths. Its count
  on one edge is a quasipolynomial of tight degree. On growing
  intervals the maximal odd count has a sharp threshold.
  This does not bound the frequency of basin changes.
tags: []
sources: []
id: L16118
statement: |
  Use T(2v)=v, T(2v+1)=3v+2, binary logs, J_t the odd
  count before t and Z_t=(T^t,J_t). Take x uniform among
  integers in [2^B,2^(B+1)), floor(B/8)<=m<=floor(B/2),
  3B/4<=n<=B. Condition on distinct Z_n at x,x+1.
  Name the two Z_m classes low and high by increasing count,
  x low on ties. A row (a,c) has site T^m(3^a x+c) and
  count a+J_m(3^a x+c). For integers 1<=d<=H<=sqrt(B)
  outside conditional probability O(1/d+H^2/B) all rows
  0<=a<=H, |c|<=2^(3H) belong to these classes.
  For each d<=a<=H the distance from c=0 to the nearest
  low row has log 2a+O(sqrt(a ln(2a))) outside conditional
  probability O(1/sqrt(d ln(2d))+H^2/B). For fixed 0<e<1
  outside conditional probability O_e(1/d+H^2/B) every
  2^h u+j for u=x,x+1, d<=h<=H, 1<=|j|<=2^(e h)
  has high Z_(m+h), meaning equality with the high Z_m.
  On the closed grid 2^h x+j, 0<=j<=2^(h+r), 0<=h,r<=H,
  use Z_(m+h) for the colors. Let K be the greatest a>=1
  with a low row 1<=c<3^a, 3 not dividing c, default zero.
  Then Pr(K>=k)<<1/k for k>=1. For r=0 the low count Q_h
  is a quasipolynomial for all h>=0, identically one for K=0,
  otherwise of degree K with leading coefficient
  n_K/(2*3^(K-1) K!), n_K the number of such top rows.
  On two-colored grids with r=0 the change count A_h is
  2 Q_(h-1)-1+O_K(h^(K-2)) for 3<=h<=H, exactly
  2 Q_(h-1)-1 for K<=1.
  For H=o(sqrt B), d tending to infinity, with conditional
  probability tending to one, uniformly for d<=r and
  4r/lambda<=h<=H, lambda=2-log_2 3, the maximum J_h(j)
  over interior low points is r/lambda+O(sqrt(r ln(2r))).
  On further requiring h/r>=q(B) tending to infinity, the
  logs of the numbers of interior low points, isolated
  interior low points and changes each are asymptotic to
  (r/lambda) log_2(h/r) uniformly in conditional probability.
  On any two-colored grid, for R(y)=3y+2^v_2(y) at every
  i>=m, R^i at a point of parent color u equals 2^h R^i(u).
  Dates, depths, tags, offsets and B are integers.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14135, L14552, L15406]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16118_conditional_low_rows

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16118_conditional_low_rows/_proof|_proof]]: Thin the affine family while keeping the surviving edge.
Count the sites at the first downward crossing, then
enumerate refinements by inverse gaps.

[[theory/models_computation/tao_power_rate/L16118_conditional_low_rows/evidence/_index|evidence/]]: Check first downward crossings, exact low-row counts,
transport of lifts, and the error in the edge count.

***

**The lower-count class has a tight random degree on a
single refined edge. Enlarging the parent interval changes
that degree on a predictable scale.**

## Statement

Use $T(2v)=v$, $T(2v+1)=3v+2$. Write $J_t(y)$ for
the number of odd inputs before date $t$, and
$Z_t(y)=(T^t y,J_t(y))$. Choose $x$ uniformly among
the integers in $[2^B,2^{B+1})$. Take integers
$$
 \lfloor B/8\rfloor\le m\le\lfloor B/2\rfloor,\qquad
 3B/4\le n\le B,\qquad 1\le d\le H\le\sqrt B.
$$
All probabilities in the statement condition on
$S_n=\{Z_n(x)\ne Z_n(x+1)\}$. Order the parents $x,x+1$
by increasing $J_m$, with $x$ first on a tie. Call them
$L,U$ and call $Z_m(L),Z_m(U)$ the low and high colors.
A row $(a,c)$, for integer $a\ge0$ and integer $c$ with
$y=3^a x+c>0$, has color $(T^m y,a+J_m(y))$. Set
$\theta=\log_2 3$, $\lambda=2-\theta$.

**Intervals.** Except with probability $O(1/d+H^2/B)$
all rows with $a\le H$ and $|c|\le2^{3H}$ have one of
the two colors. Except with probability
$O(1/\sqrt{d\ln(2d)}+H^2/B)$, simultaneously for
$d\le a\le H$,
$$
 \log_2\min\{|c|:(a,c)\text{ is low}\}
       =2a+O(\sqrt{a\ln(2a)}).                                  \tag{1}
$$
In particular the minimum exists and is positive on
this event. For every fixed $0<e<1$, except with
probability $O_e(1/d+H^2/B)$, both $u=x,x+1$ satisfy
$$
 Z_{m+h}(2^h u+j)=Z_m(U),\qquad
 d\le h\le H,\quad 1\le |j|\le2^{e h}.                          \tag{2}
$$

**One edge.** Color $2^h x+j$, $0\le j\le2^{h+r}$,
by $Z_{m+h}$, where $h,r$ are nonnegative integers.
All grids $h,r\le H$ have only the two colors on the
first event above. For $r=0$ let $Q_h$ count low points
including the low endpoint. For $a\ge1$ let $n_a$ count
low rows with $1\le c<3^a$ and $3\nmid c$. Let $K$ be the
largest $a$ with $n_a>0$, or zero if none. Then
$\Pr(K\ge k\mid S_n)\ll 1/k$ for every integer $k\ge1$.

For all $h\ge0$, even when there are extra colors, $Q_h$
is identically one for $K=0$. Otherwise it is a
quasipolynomial of period dividing $2\cdot3^{K-1}$
with leading term
$$
 \frac{n_K}{2\cdot3^{K-1}K!}h^K.                               \tag{3}
$$
A quasipolynomial means a polynomial on each residue
class. When $r=0$ and there are only two colors, the
number $A_h$ of changes between consecutive points for
$3\le h\le H$ satisfies
$$
 A_h=2Q_{h-1}-1+O_K(h^{K-2}),                                   \tag{4}
$$
with zero error for $K\le1$.

**Growing intervals.** Suppose $H=o(\sqrt B)$ and
$d\to\infty$. With probability tending to one, uniformly
for $d\le r$, $4r/\lambda\le h\le H$,
$$
 \max_{j\text{ interior low}}J_h(j)
    =r/\lambda+O(\sqrt{r\ln(2r)}).                              \tag{5}
$$
Require further that $h/r\ge q(B)$ for any prescribed
$q(B)\to\infty$. For each of the numbers of interior
low points, isolated interior low points, and changes
of color, its binary logarithm is asymptotic to
$$
 (r/\lambda)\log_2(h/r)                                         \tag{6}
$$
uniformly in conditional probability. Isolated means
both neighbors have the other color.

For $R(y)=3y+2^{v_2(y)}$, every grid point of parent
color $u$ satisfies $R^i(2^h x+j)=2^h R^i(u)$ for every
$i\ge m$.

## What it says

The two colors transfer to any binary label invariant
above a fixed cutoff, since the exposed paths through
the comparison dates stay above that cutoff for large
$B$. Both colors may carry the same label. For a signed
product of two neighboring differences of binary length
increments of $R$, changing the order of the colors
reverses both differences. Thus the sum over any grid
with only two colors equals the parent product times
the number of changes when both dates are at least $m$.

## What it does not give

Survival through $n$ need not imply different eventual
basins. A high conditional probability does not control
the mean number of changes, and the transport of both
signs does not estimate the original product.

## What was on file and what is new

L14552 bounds class counts in growing windows. L15456
studies oriented splits of whole families. Here the
conditioning retains a specified neighboring pair of
probability comparable to $B^{-1/2}$. The location
estimate treats all signed intercepts together. Equations
(3)–(6) distinguish consecutive depths and growing parent
intervals. These comparisons concern the corpus only.

## Standing

Author-recorded at tier 0. The card author (GPT-6) read
the working arguments on isolated copies, tripling, and
low rows. The proof combines the centered first crossing
with a stopped class count and derives the uniform
estimates and grid counts. No independent verification
record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
bounds survival for a pair. [[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_index|L15406]]
bounds count reversals and gives intercept contraction.
[[theory/models_computation/tao_power_rate/L14552_synchronized_classes_in_growing_windows/_index|L14552]]
supplies the three-row bound and the restart estimate for
the number of classes. Only their fair-bit parts enter.

## How to verify

Check in the [proof](_proof.md) which prefix is retained
in the stopped estimates, why a first crossing admits
only boundedly many states at one date, and where the
number of odd departures controls the grid counts.
The [[theory/models_computation/tao_power_rate/L16118_conditional_low_rows/evidence/_index|finite checks]]
test the crossing and grid arithmetic.

## Roadmap

The conditional bounds leave open the frequency of
actual basin changes with this geometry.
