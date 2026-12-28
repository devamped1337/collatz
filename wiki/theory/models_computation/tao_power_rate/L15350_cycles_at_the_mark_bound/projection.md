---
name: theory/models_computation/tao_power_rate/L15350_cycles_at_the_mark_bound/projection
desc: |
  Use the rational Subspace Theorem to constrain seven
  out of eight observations. Two weighted graph bounds
  give the exponent for the number of starts.
tags: []
sources: []
created: 2026-12-26T08:04:25Z
updated: 2026-12-26T08:54:43Z
---

# theory/models_computation/tao_power_rate/L15350_cycles_at_the_mark_bound/projection

***

We finish the [counting proof](counts.md). All logarithms are
binary. Use the [energy estimate](energy.md) with $c,e$ as
there. The separation step adapts the proof of [[theory/g2_divergence/L13886_descent_with_adaptive_corrections/_index|L13886]] at
its estimates (M5) to (M7). Only residues are observed here.

## Eight observation windows

The limiting profile has $F(0)=0$, $F\ge0$ and upper slope
$\beta=(2\theta-3)/3<1/10$. Its future infimum
$g(t)=\inf_{v\ge t}F(v)$ is nondecreasing with the same upper
slope bound. Indeed values approaching the infimum either lie
beyond the later endpoint or give that bound by going forward
to it. Thus $g$ is continuous.

Fix a sufficiently small $\eta>0$. At a proposed width $u$,
start the first window at $t_1=0$. Each next $t_i$ is the
first date at or after $t_{i-1}+u$ with $F(t_i)-g(t_i)\le\eta$.
It exists by continuity and by approximating the infimum on
the remaining ray. A gap between windows adds no increase of
$g$. On its interior $F>g+\eta$, so the infimum from the
preceding end is still the infimum from the next start.
Write
$$
 d_i=g(t_i+u)-g(t_i),\quad 0\le d_i\le\beta u,\qquad
 G=\sum_{i=1}^8 d_i=g(t_8+u).
$$
On a mesh from $1/7$ to $1/5$ with steps at most $\eta$, take
the first $u$ with $7u>1+G+10\eta$. The upper endpoint works
since $G\le8\beta u$. The starts and ends are nondecreasing
in $u$ by the first-date rule, so $G$ also is nondecreasing.
It follows that
$$
                    10\eta<7u-1-G\le17\eta.                    \tag{1}
$$
Fix these dates before passing to the retained paths and exact
indices of the [extraction](counts.md). For each fixed $\eta$
only a fixed compact interval of the profile is used.

## Seven vanishing residues

On at most eight retained paths take any signed sum with
coefficients $1,-1$, repetitions allowed. Let $U_i$ be the
resulting signed sum of the integer sites at $j_i$, and
$$
         X_i=U_i/L_{j_i}=2^{h_{j_i}}3^{-j_i}U_i.
$$
Uniformly for $i<k$,
$$
 |X_k-X_i|\le2^{-mg(t_i)+o(m)},\qquad |X_i|\le 2^{m+o(m)}.     \tag{2}
$$
The first bound sums the increments $c_s/(3L_s)$ of the
normalized sites. There are $O(m)$ terms, $0<c_s\le1$, and
all intermediate clock dates are at least $t_i-o(1)$.
The common profile and continuity of $g$ give the estimate.

Suppose the signed residues vanish in a set $O$ of seven of
the eight windows. Thus $2^{B_i}\mid U_i$ for $i\in O$. We
first prove that for all sufficiently large $m$ some $U_i$
there is zero. Suppose otherwise on a subsequence.

Use the coordinate forms at two and three, and at infinity use
successive differences in the observed order followed by the
last coordinate. The forms at each place are linearly independent.
The product of the two finite absolute values on $X_i$ is at
most $2^{-h_{j_i}-B_i}3^{j_i}$. By (2) and the last observed
index $l=\max O$, the logarithm of the product of all forms
over the three places divided by $m$ is at most
$$
 \begin{aligned}
 1+\sum_{i\in O}(F(t_i)-u)
             -\sum_{i\in O,\ i<l}g(t_i)+o(1)
 &\le 1+g(t_l)-7u+7\eta+o(1)\\
 &\le 1+G-7u+7\eta+o(1).
 \end{aligned}
$$
The last bound is strictly negative with fixed margin by (1).

All observed durations are nonnegative. Clearing a common
power of three preserves this product and gives an integer
vector of height at most $2^{O(m)}$. By the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]] in fixed dimension at least two there is a fixed
nontrivial rational relation on a further subsequence.
Here the negative exponential bound gives the required
negative power of height. We give the reduction to smaller
dimensions to handle possible zero coefficients.

Group consecutive observed indices, initially as singletons.
A group is represented by its last coordinate, with its
original bound at two and, up to a bounded factor, the bound
$3^{j_p}$ at three from its first index $p$. Take the last
participant in the relation and its immediately preceding
surviving coordinate $i$. A predecessor exists since none
of the surviving coordinates is zero. Every participant before
the last has ternary bound at most that of $i$ up to a bounded
factor. Solving for the last participant gives it this bound.
Delete $i$ and join its group to that of the last participant,
even if $i$ had coefficient zero.

Let $p$ be the first index of the last participant's group
just before this operation. The predecessor's old ternary
bound is retained and the one at $p$ drops out. Removing the
binary bound of $i$ and its outgoing real difference raises the
normalized log bound in total by at most
$$
          t_i+u+g(t_i)-\theta j_p/m+o(1)\le o(1).
$$
Indeed $t_p\ge t_i+u$ and
$\theta j_p/m=t_p+F(t_p)+o(1)$. Any earlier real difference
now ending later keeps its bound by (2). These comparisons
are of upper bounds and also apply if a difference vanishes.
Repeat the argument on the surviving coordinates with their
new bounds. After finitely many steps dimension one would
give product less than one for a nonzero integer at infinity,
two and three. This contradicts the product formula. This
proves the desired zero uniformly, since the argument applies
to any counterexample subsequence.

From such a zero, (2) gives $|U_i|\le2^{\eta m+o(m)}$ at
each earlier start. At observed positions this forces zero
by divisibility. From a zero at $i$ the bound at a later $k$ is
$$
              |U_k|\le 2^{m(g(t_k)-g(t_i)+\eta)+o(m)} .
$$
The next observed position gains at most $2\beta u$, since
there is at most one omission. Thus $2\beta u+\eta<u$ forces
zero successively at all observed positions. At an omitted
position $i$ the number of possible residue discrepancies
from zero is at most
$$
          \mathcal B_i=2^{m(\eta+\mathbf1_{i=8}d_7)+o(m)}.
$$
Indeed use a later zero unless the omitted position is last,
when the preceding zero gives the stated extra $d_7$.
If all eight vanish, selecting seven including the first
forces $U_1=0$. In particular the eight symbols together
identify the initial integer by taking a difference.

## Two applications of a graph inequality

For a finite bipartite graph write $C_X,C_Y$ for the numbers
of ordered vertex pairs on each side having a common neighbor,
each counted once and including repeated vertices. Then the
square of the number of edges is at most $C_X C_Y$. For
degrees $d(x),d(y)$, Cauchy on edges bounds this square by
the product of the sums of $d(x)/d(y)$ and its reciprocal.
At each fixed $y$ the first sum there is at most the largest
degree of a neighbor, at most the number of $y'$ sharing a
neighbor with $y$. The other sum works in reverse. For positive
integer vertex weights, replace vertices by that many copies,
joining all copies across each edge. This proves the weighted
inequality with product weights for edges and for pairs.

Join the first four symbols of each retained path to its last
four. This is a simple graph by the first-site conclusion above.
Write $N$ for its number of edges. In the group of symbol $i$,
let $P_i(z)$ count ordered differences $z$ of elements of
$\mathcal S_i$. For each side $I$ let $\mathcal D_I$ consist of
the distinct shifts between ordered vertex pairs sharing a
neighbor. Each shift is a difference of two paths vanishing
outside $I$. The pair count on side $I$ is at most
$$
 W_I=\sum_{z\in\mathcal D_I}\prod_{i\in I}P_i(z_i).
$$
Thus $N^2\le W_{\{1,2,3,4\}}W_{\{5,6,7,8\}}$.

For fixed $I$ make a second graph. The distinct shifts in
$\mathcal D_I$ join their first two coordinates to their last
two. Give a vertex on coordinates $i,j$ weight
$P_i(z_i)P_j(z_j)$. Its graph has total edge weight $W_I$.
A shift $(u_i,u_j)$ between two vertices sharing a neighbor
is a signed sum of four paths vanishing outside $i,j$.
Comparing two such shifts agreeing at $i$ gives a signed
sum of eight paths vanishing on seven positions. Fixing one
reference shift at that $i$ therefore leaves at most
$\mathcal B_j$ possibilities at $j$, and conversely at most
$\mathcal B_i$ choices at $i$ given the value at $j$.

Set $H_i(u)=\sum_z P_i(z)P_i(z+u)$. The weighted pair count
on side $\{i,j\}$ is bounded by
$$
 \sum_{(u_i,u_j)\ {\rm realized}} H_i(u_i)H_j(u_j)
        \le (\mathcal B_i\mathcal B_j)^{1/2}
                   \|H_i\|_2\|H_j\|_2.
$$
The sum is over distinct realized shifts, and each factor
counts all possible bases with their weights. Apply Cauchy
using the two multiplicity bounds. Expanding the square
gives $\|H_i\|_2^2=E_4(\mathcal S_i)$ by moving two terms
to each side of the difference equation. Squaring the bound
on $N^2$ and applying the second graph inequality on each
side yields
$$
              N^4\le\prod_{i=1}^8
                   \mathcal B_i^{1/2}\sqrt{E_4(\mathcal S_i)}.
$$

Use $\log N/m\to\alpha$ and the [energy bound](energy.md).
Since $d_7\le G$, (1) gives
$$
 \begin{aligned}
 \alpha&\le4cu-\tfrac12 eG+\tfrac18 d_7+O(\eta)\\
 &\le \frac{4c}7+
       \left(\frac{4c}7-\frac e2+\frac18\right)G+O(\eta).
 \end{aligned}
$$
The coefficient is negative since $e>1$ and $4c/7<0.073074$.
The implied constant in $O(\eta)$ here is absolute. Let
$\eta\downarrow0$ after taking the limit at fixed observations.
This proves $\alpha\le4c/7$ in both counts and finishes the
[claim](_index.md).
