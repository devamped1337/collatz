---
name: theory/models_computation/tao_power_rate/L16024_initial_credit_on_the_odd_inverse_tree
desc: |
  The minimum initial credit for a prescribed odd inverse
  flow is a limit of finite rational tests. The delays of
  the tilted minima give its value up to a bounded error
  and characterize attainment at the maximal rate.
tags: []
sources: []
id: L16024
statement: |
  On positive odd integers let Ux be the odd part of 3x+1.
  In the first-visit tree at 1, a unit means 3 does not divide
  the site. Kf(y)=sum_(Ux=y,x>1)(y/x)f(x), J restricts K to
  units, and depth is the odd count to 1. Fix d>=1, q odd
  divisible by 3, phi periodic modulo 2^d q on odds with
  values in [0,1] and zero on units, and 0<=a<=1. Let C(m)
  be the infimum of g(1)+a over finite real h,g on the tree
  with h>=0, h(1)>=m, Kh>=h, h+Kg<=1+g, finite sums, g>=-a
  on units and g>=-phi on leaves. Allow infinity for an empty
  set. On units put c=1-a+a J1+K phi. For m>=0 and n>=1 let
  V_n be the supremum over weights in [0,1] nonincreasing
  down unit paths of m times the infimum of their sum on n
  sites from the root minus sum_(unit y at depth<n) r(y)c(y)/y,
  with r the weights. Then C(m)=sup_n V_n. Any finite infimum
  is attained with Kh=h and h(1)=m. Restricting all inverse
  gaps to <=G for G>=7, including in c, gives V_(n,G)
  between V_n and V_n+2n 4^n 2^(-G). Put P_n(y,0)=0 and for
  1<=k<=n set P_n(y,k)=k min_(k<=j<=n)
  (c(y)+J P_(n-1)(.,j-1)(y))/j with integer indices. V_n is
  max_(0<=k<=n)(km-P_n(1,k)), also with truncated data.
  P(y,k)=lim_n P_n(y,k) exists. Its successive increments
  s_k(y) are nonnegative nondecreasing with s_(k+1)=max(s_1,J s_k).
  C(m)=sum_(k>=1) max(m-s_k(1),0).
  Put alpha=2/3+mean phi over all odd classes, B_j the sum of
  reciprocals at odd depth j, b=lim B_j and A=alpha b.
  Use T(2x)=x, T(2x+1)=3x+2. For each unit z in the tree with
  2^(i/16) T^i z>=z for all i>=0 put t_z=depth(z), p_z=alpha
  times the limit as j tends to infinity of the sum of 1/x
  over odd starts first minimizing 2^(i/16) T^i x at site z
  with j odd departures before the minimum. Sum p_z=A.
  For 0<=m<=A the three quantities C(m),
  sup_(n>=0)(nm-alpha sum_(j<n)B_j), and
  inf_(0<=eta_z<=1, sum eta_z p_z=m) sum eta_z p_z t_z
  are all infinite or all finite within O_(d,q)(1) of each
  other. They are finite for m<A, and at m=A iff
  sum_z t_z/z is finite. For m>A one has C(m)=infinity.
  [map: positive odd return U and shortcut T]
status: proved
tier: 0
depends_on: [L16020, L16023]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16024_initial_credit_on_the_odd_inverse_tree

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16024_initial_credit_on_the_odd_inverse_tree/_proof|_proof]]: Split a flow on finite paths and bound loss to large
gaps when passing to infinite depth. For the delay
formula move the binary part of the reward through
a fixed number of levels and thin the strict rows
at their first tilted minima.

[[theory/models_computation/tao_power_rate/L16024_initial_credit_on_the_odd_inverse_tree/evidence/_index|evidence/]]: Compare the cost recursion to direct flow allocation
and enclose the three-level gain by exact fractions.
Cut paths at two tilts and compare the cheapest retained
delays with their common-horizon formula.

***

**Finite trees determine the full cost of a prescribed
root flow. At the maximal rate, finite credit is equivalent
to a finite mean delay from the tilted minimum.**

## Statement

Let $Ux$ be the odd part of $3x+1$ for $x$ positive and odd.
Use the first-visit tree at one with the loop deleted.
Depth counts odd departures to one. A unit satisfies $3\nmid y$,
and the other sites are leaves. Set
$$
 Kf(y)=\sum_{Ux=y,\ x>1}\frac yx f(x),\qquad
 Jf(y)=K(f\mathbf1_{3\nmid\cdot})(y)\quad(3\nmid y).
$$
Fix $0\le a\le1$, integers $d\ge1$ and $q\ge1$ odd with
$3\mid q$, and $0\le\phi\le1$ on the positive odds, zero on
units and periodic modulo $2^d q$. For $m\ge0$ let $C(m)$
be the infimum of $g(1)+a$ over pointwise finite real
functions on the tree with finite sums satisfying
$$
 h\ge0,\quad h(1)\ge m,\quad Kh\ge h,\quad h+Kg\le1+g,\qquad
 g\ge-a\ \text{on units},\quad g\ge-\phi\ \text{on leaves}.
$$
An empty infimum is $+\infty$. Put $c=1-a+aJ1+K\phi$ on
units and zero on leaves.

### Finite tests

For $n\ge1$ use unit sites of depth less than $n$. Let $p$
range over paths of $n$ sites starting at one and $r$ over
weights in $[0,1]$ nonincreasing from parent to child. Then
$$
 \begin{aligned}
 V_n&=\sup_r\left\{m\inf_p\sum_{y\in p}r(y)
         -\sum_{\substack{y\ \mathrm{unit}\\\mathrm{depth}(y)<n}}
                          \frac{r(y)c(y)}y\right\},\\
 C(m)&=\sup_{n\ge1} V_n .                                      \tag{1}
 \end{aligned}
$$
Whenever $C(m)$ is finite it is attained with $Kh=h$ and
$h(1)=m$. Restrict the gaps $g$ in $3x+1=2^g y$ to $g\le G$
throughout, including in $c$, with integer $G\ge7$. Then
$$
                0\le V_{n,G}-V_n\le 2n4^n2^{-G}.               \tag{2}
$$

At any unit $y$ put $P_n(y,0)=0$ including $n=0$. For
integers $1\le k\le n$ use
$$
 P_n(y,k)=k\min_{k\le j\le n}
       \frac{c(y)+J P_{n-1}(\cdot,j-1)(y)}j                    \tag{3}
$$
with integer $j$. Then
$V_n=\max_{0\le k\le n}(km-P_n(1,k))$ over integers $k$,
also with truncated data. Put
$$
 P(y,k)=\lim_{n\to\infty}P_n(y,k),\qquad
 s_k(y)=P(y,k)-P(y,k-1)\quad(k\ge1).
$$
These limits exist, the $s_k$ are nonnegative and nondecreasing
in $k$, and
$$
 s_{k+1}=\max\{s_1,Js_k\},\qquad
 C(m)=\sum_{k\ge1}(m-s_k(1))_+ .                               \tag{4}
$$

### Delay of the tilted minimum

Write $B_j$ for the reciprocal sum at odd depth $j$, $B_0=1$,
$b=\lim_j B_j$ and $\alpha=2/3+\bar\phi$, with $\bar\phi$
the uniform mean over all odd classes modulo $2^d q$. Put
$A=\alpha b$. Take $T(2x)=x$, $T(2x+1)=3x+2$ and let
$\Lambda(x)$ be the site at the first minimum of
$2^{i/16}T^i x$ over integers $i\ge0$. Use all **unit heads**
$z$ in the tree, meaning $\Lambda(z)=z$, and put
$$
 t_z=\mathrm{depth}(z),\qquad
 p_z=\alpha\lim_{j\to\infty}
    \sum_{\substack{x\ \mathrm{odd},\ \Lambda(x)=z\\
                   j\ \mathrm{odd\ departures\ before\ the\ minimum}}}
    \frac1x .
$$
Then $\sum_z p_z=A$. For $0\le m\le A$ set
$$
 \begin{aligned}
 D(m)&=\inf_{\substack{0\le\eta_z\le1\\\sum_z\eta_z p_z=m}}
                          \sum_z\eta_z p_z t_z,\\
 H(m)&=\sup_{n\ge0}\left(nm-\alpha\sum_{j<n}B_j\right).
 \end{aligned}
$$
The three quantities $C(m),D(m),H(m)$ are all infinite or
all finite and within $O_{d,q}(1)$ of each other. They are
finite for $m<A$, and at $m=A$ exactly when
$$
                         \sum_z t_z/z<\infty.                    \tag{5}
$$
For $m>A$ we have $C(m)=+\infty$.

## What it says

For rational data (3) on a truncated tree uses only rational
arithmetic. The largest flow with zero initial credit is $s_1(1)$.
The thresholds $s_k(1)$ tend to $A$. For an approximation
up to bounded additive error one can retain the heads with the
smallest delays first, splitting the last tie.

## What it does not give

The error in (2) controls the gaps at a given horizon.
It gives no rate in the horizon $n$, no value for $b$, and
no decision about (5). Attainment of a finite minimum in
(1) does not imply that $C(A)$ is finite.

## What was on file and what is new

L14191 gives increasing averages of reciprocal first visits.
L16023 determines the supremal rate with a recurring charge.
Here the weights in (1) can vary among branches. Even at three
levels this can give a strictly higher lower bound than a
common stopping date, as the [proof](_proof.md) illustrates.

## Standing

Proved at tier 0. The GPT-6 card author read the working
arguments for initial credit, finite tests, and fixed leaf
allowances and derived the proof here. The finite tests require
no estimates on first visits. For (5) the author used the
input statements and the inverse-list calculation in L16023.
No independent verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L16020_strict_arrivals_at_tilted_heads/_index|L16020]]
supplies the strict rows in fixed odd residue classes, the
head weights, and the summable approximation of $B_j$ by
cumulative head weights at tilt $1/16$.
[[theory/models_computation/tao_power_rate/L16023_adaptive_rewards_on_odd_inverse_paths/_index|L16023]]
gives the maximal rate and the conserved mass dominating
reciprocals on units. Its proof gives the periodic approximation
after a fixed number of inverse gaps. Both inputs are tier 0.

## How to verify

In the [proof](_proof.md) check the control of large gaps when
passing to infinite depth, the integer knots in (3), the
direction of the shift in the reward, and the delay sum at
the endpoint. The [[theory/models_computation/tao_power_rate/L16024_initial_credit_on_the_odd_inverse_tree/evidence/_index|finite checks]]
compare the recursion with a direct allocation of flow, test
the three-level example, and recombine rows at their minima.

## Roadmap

The credit formulas are proved. Deciding (5) would settle
attainment at the maximal rate for every fixed allowance above.
