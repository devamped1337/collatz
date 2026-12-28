---
name: theory/models_computation/tao_power_rate/L16024_initial_credit_on_the_odd_inverse_tree/_proof
desc: |
  Split a flow on finite paths and bound loss to large
  gaps when passing to infinite depth. For the delay
  formula move the binary part of the reward through
  a fixed number of levels and thin the strict rows
  at their first tilted minima.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16024_initial_credit_on_the_odd_inverse_tree/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L16024_initial_credit_on_the_odd_inverse_tree/_index|L16024]].
Sections 1–4 use only the tree and its edge weights. The
comparison to the delays in Sections 5–6 uses L16020 and L16023.

## 1. Flow and credit

Since $h=0$ at leaves we can set $g=-\phi$ there. This
respects their inequalities and only helps their parents.
On units write $f(y)=h(y)/y$ and $u(y)=(g(y)+a)/y$.
Write $x\to y$ for a **unit** child, always with $x>1$.
Then $f,u\ge0$ and the constraints become
$$
 f(y)+\sum_{x\to y}u(x)\le c(y)/y+u(y),\qquad
 f(y)\le\sum_{x\to y} f(x).
$$
We may decrease $f$ to a conserved flow of mass $m$.
Start it at $m$ and divide its value at each parent among
its children in proportion to their old values, using zero
when the total is zero. All sums are finite by the original
constraints. Conversely any such flow with finite nonnegative
credits satisfying the budget gives an admissible pair with
$Kh=h$ and $h(1)=m$. The objective is $u(1)$.

Since $y/x\le4\cdot2^{-g}$ at gap $g$, we have $K1\le4$,
$0\le c\le5$. Thus each level has finite total reward
$\sum c(y)/y$ and inductively finite total credit.
Multiply the budgets by $r(y)$ and sum through depth $n-1$.
Internal credits remain on the left with nonnegative
coefficients $r(\mathrm{parent})-r(\mathrm{child})$.
The term $r(1)u(1)$ on the right is at most $u(1)$.
The weighted flow sum is at least $m$ times the infimum
of path lengths in these weights, by conservation.
This proves $C(m)\ge\sup_n V_n$.

On the finite tree with gaps at most $G$, impose the budgets
with $c_G$, and require conservation except at the last level.
Use no child credits there. Every unit has a retained unit
child. Take gap four or five according to the required parity,
and increase it by two if necessary. The residues $2^g y$
and $2^{g+2}y$ cannot both be one modulo nine. These gaps
also avoid the excluded loop.

For a given split of $m$ over paths, the least credits are
obtained upwards by
$$
 u(y)=\left(f(y)-c_G(y)/y+\sum_{x\to y}u(x)\right)_+ .
$$
Unfolding the maximum, $u(1)$ is the largest sum of
$f(y)-c_G(y)/y$ over sets closed back to the root, including
the empty set. This equals the maximum of the weighted sum
over monotone $r$, by integration of the zero-one upper level
sets of $r$.

Minimizing over splits gives $V_{n,G}$. For detail, the payoff
vectors against all zero-one choices form a compact convex
set as the split varies. If the least possible maximum
coordinate exceeds $t$, the set is disjoint from the closed
orthant of vectors with every coordinate at most $t$.
Take closest points of the two sets. The vector from the
orthant to the compact set strictly separates them, by
differentiating squared distance on segments from those points.
It is nonnegative since the orthant is unbounded downwards.
Normalize its entries to sum to one. Their mixture of zero-one
weights gives payoff above $t$ against every split, including
each pure path. Let $t$ increase to the minimum. The opposite
inequality follows by testing any weight against a minimizing
split.

## 2. Two truncations

Restricting weights from the original tree gives
$V_n\le V_{n,G}$ since path infima can only increase and costs
decrease. Conversely extend finite weights to each missing
subtree by copying the last retained weight downwards.
A path leaving the truncated tree costs at least as much
in weights as a retained continuation from the same parent.
The extra reward penalty is at most its value at all weights
one. In supremum norm
$$
 \|J\|,\|J_G\|\le4,\qquad
 \|J-J_G\|,\|c-c_G\|_\infty\le4\cdot 2^{-G}.
$$
For $c$ the unit and leaf terms use disjoint gaps, with
coefficients at most one. Telescoping powers gives
$$
 \|J^j c-J_G^j c_G\|_\infty\le 5(j+1)4^j2^{-G}.
$$
Summing for $j<n$ proves (2).

Suppose $V=\sup_n V_n<\infty$. Take finite minimizers at
$G=4n+7$. Extend both $f$ and $u$ by zero to omitted sites.
Their root credits are at most $V+o(1)$, and all budgets
hold with the full $c$. Each fixed credit is bounded by
the root credit plus the sum of the rewards $c(y)/y$
along its finite prefix. Each flow value is at most $m$.
Pass to a coordinatewise convergent subsequence by diagonal
selection. Fatou gives the budget inequalities.

To prove conservation one must also rule out flow lost
through children whose gaps tend to infinity. Fix $y$ and
a positive integer $k$. In each sufficiently long finite
tree sum the budgets on $k$ levels starting with all children
of $y$ of gap above $L$. Their total flow is repeated on
each level. Their initial credits sum to at most
$u(y)+5/y$ by the budget at $y$. Hence
$$
 k\sum_{\substack{x\to y\\g>L}} f(x)
 \le u(y)+5/y+
     \sum_{\substack{x\to y\\g>L}}\frac1x\sum_{j<k}J^j c(x)
 \le u(y)+5/y+\frac{8\cdot4^k2^{-L}}y .
$$
The last bound uses $5\sum_{j<k}4^j$ and
$\sum_{g>L}4\cdot2^{-g}$. Take $k$ large first, then $L$
large. The remaining finite sum passes to the limit, giving
conservation. The limiting root flow is $m$, and the root
credit is at most $V$. This proves (1) and attainment.
When $V$ is infinite the first inequality already suffices.

## 3. The scalar recursion

For the $n$ levels below and including a unit $y$, let
$P_n(y,t)$ denote the infimum of total cost
$\sum_x (y/x)c(x)r(x)$ subject to minimum path length
in weights at least $t$, $0\le t\le n$. The cost is finite,
nondecreasing and convex in $t$, by mixing admissible
weights. It is zero at zero. We prove by induction that
it is affine between consecutive integers.

For $t>0$ the root weight $u$ must be at least $t/n$.
It suffices to use $u\le\min(t,1)$, since when $t\le1$
the weight $t$ at the root alone is feasible. Divide all
remaining weights by $u$. Each child now needs minimum
length $t/u-1$. The subtrees can be optimized independently,
even with countably many children, by choosing errors with
summable weighted total as small as desired. Thus with
$s=t/u$ the required cost is
$$
 t\min_{\max(1,t)\le s\le n}\frac{N(s)}s,\qquad
 N(s)=c(y)+J P_{n-1}(\cdot,s-1)(y).
$$
For $n=1$ this gives $t c(y)$. By induction $N$ is convex
and affine between integer knots. The ratio is monotone
on each piece, since the sign of its derivative is the
sign of $sN'(s)-N(s)$. This last expression is constant
on each open piece and jumps only upwards. Consequently
the ratio decreases up to a minimizing knot and increases
afterwards, allowing ties. Up to the last minimizing knot
the cost is linear from zero. Beyond it the cost is $N(t)$.
This proves the interpolation and (3), including on the
truncated tree.

Optimizing $mt-P_n(1,t)$ gives $V_n$, by taking $t$ equal
to the path infimum in one direction and using arbitrarily
close cost approximations in the other. Linear interpolation
allows integer $t$. At fixed $k$ the values $P_n(y,k)$
decrease with $n$ by extending weights with zeros. Their
limits have nonnegative nondecreasing increments by convexity.
If $s_{n,k}$ denotes the increment at $k$, the same description
of the minimum gives
$$
 s_{n,k+1}=\max\{s_{n,1},J s_{n-1,k}\}\qquad(1\le k<n).
$$
Indeed up to the last minimizing knot all slopes of $N$
on the preceding pieces are at most the minimum ratio,
by convexity and the minimizing property. Afterwards they
are at least that ratio. For fixed $k$, the all-ones cost
through $k$ levels bounds $P_n(\cdot,k)$ by
$5\sum_{j<k}4^j$. Dominated convergence in each row
gives the first identity in (4). Interchanging the suprema
over $n$ and $0\le k\le n$ gives
$$
 C(m)=\sup_{k\ge0}\{km-P(1,k)\}
     =\sum_{k\ge1}(m-s_k(1))_+ ,
$$
since the consecutive increments in the supremum decrease.
In particular the largest possible mass at zero credit
is $s_1(1)$, using attainment at finite cost. The cost is
finite below $\lim_k s_k(1)$ and infinite above it.

## 4. A strict gain at three levels

Take $a=1$, $\phi=\mathbf1_{3\mid\cdot}$, so $c=K1$,
and $m=3/10$. For $n=3$ the best common stopping date gives
$$
 \max_{0\le k\le3}\left(km-\sum_{j=1}^k B_j\right)
                         <37435/10^6 .
$$
Indeed $J^j c(1)=B_{j+1}$. Use root weight one, then
$1/2$ on both remaining levels except on the branch through
$85$, where the successive weights are one and zero.
Every path has length two in the weights. This gives
$$
 2m-B_1-\tfrac12\left(B_2+B_3+
            (K1(85)-K^21(85))/85\right)>40475/10^6 .
$$
The [[theory/models_computation/tao_power_rate/L16024_initial_credit_on_the_odd_inverse_tree/evidence/_index|exact bounds]]
use gap limit $28$ for the reciprocal sums $K^j1(y)/y$
at $y=1,85$, $j\le3$. The omitted part is at most
$j4^j 2^{-28}/y$ by telescoping powers, and the retained
terms are added as exact fractions. This example concerns
a finite horizon at a mass above the sustainable rate.

## 5. Shifting the reward

By [[theory/models_computation/tao_power_rate/L16023_adaptive_rewards_on_odd_inverse_paths/_index|L16023 (3)]]
the supremum of feasible masses is $A$. Thus $C(m)$ is
finite below $A$, infinite above it, and $s_k(1)\to A$.
Write $W(y)=y F(y)$ on units for the limit in that card.
Then $JW=W$, $W(1)=b$ and $W\gg1$.

We use the shifted reward $c'=J^d c$ on units. Extend
it by zero on leaves. With $I=\mathbf1_{3\nmid\cdot}$,
$$
                 c'=K^d((1-a)I)+K^{d+1}(aI+\phi).
$$
Indeed $c=(1-a)I+K(aI+\phi)$ vanishes at leaves. Both
initial tables have odd modulus $q$ and at most $d$ binary
digits. The
[[theory/models_computation/tao_power_rate/L16023_adaptive_rewards_on_odd_inverse_paths/_proof|inverse-list averages (8)–(9)]]
give a bounded function $B$ modulo $3^{d+1}q$ such that
$$
       c'(y)=B(y)+O_d(1/y),\qquad
       \operatorname{mean} B=(1-a)2/3+2a/3+\bar\phi=\alpha .
$$
Both $B$ and $c'$ vanish on leaves. The uniform error
also covers the root with its missing loop.

For a unit $v$ in the tree, let $S_v(i)$ sum $(v/x)c'(x)$
over odd starts strictly arriving at $v$ with $i$ odd
departures. Here at shortcut length $l$ the strict tests
are $T^j x>2^{(l-j)/16}v$ for $0\le j<l$. Use
[[theory/models_computation/tao_power_rate/L16020_strict_arrivals_at_tilted_heads/_index|L16020 (5)]]
on the ordinary map at tilt $1/16$. Its strict rows on
the fixed odd modulus $3^{d+1}q$ give, uniformly in $v$,
$$
 S_v(i)=\alpha r(v)+O_{d,q}((1+i)^{-3}),\qquad r(v)\asymp1 .    \tag{6}
$$
For $i>0$ the approximation error contributes exponentially
little since $x>2^{i/16}v$ and the unrestricted strict row
is bounded. For bounded $i$ the unrestricted row bound also
covers moduli beyond the stated growing range of L16020.
For a unit head $z$ we have $p_z=\alpha r(z)/z$, hence
$\sum_z p_z=A$. The cumulative head estimate of L16020 gives
$$
       \sum_{j\ge0}\left|\alpha B_j-\sum_{t_z\le j}p_z\right|
                     \ll 1 .                                   \tag{7}
$$

Retain fractions $0\le\eta_z\le1$ of these heads. On units
put $f(x)=c'(x)\eta_{\Lambda(x)}$ and $F_j=J^j f$. Every
unit has a unit head in the tree, since odd departures give
images prime to three, and the minimum occurs by the first
visit to one. For a unit $y$ let $E_y$ consist of its unit
descendants $v$, including $y$, whose first tilted minimum
through their first visit to $y$ is at the start $v$. Put
$k_v=\mathrm{depth}(v)-\mathrm{depth}(y)$ on $E_y$. Then
$$
 F_j(y)=\sum_{\substack{v\in E_y\\k_v\le j}}
       \frac yv\eta_{\Lambda(v)} S_v(j-k_v).                      \tag{8}
$$
Cut a path at its first tilted minimum through $y$. This
site is odd since a halving reduces the tilted value.
The prefix is strict, and the suffix qualifies for $E_y$.
Conversely any such prefix and suffix concatenate. A prior
visit to $y>1$ would put it on a cycle despite reaching one.
For $y=1$ a visit inside the strict prefix would give a
smaller tilted value there than at the cut. Earlier tilted
values exceed the cut value, so $\Lambda(x)=\Lambda(v)$.
This proves the formula without any assumption on orbits
outside the tree.

With all fractions one, $F_j=J^j c'\ll_d W$ by $JW=W$.
Fatou in (8) and (6) give $\sum_{v\in E_y}y/v<\infty$.
For arbitrary fractions dominated convergence now gives
$$
 H_*(y)=\lim_jF_j(y)=\sum_{v\in E_y}
       \frac yv\eta_{\Lambda(v)}\alpha r(v),\qquad
 JH_*=H_* .
$$
For the last identity use $F_j\ll_d W$ in each row.
At $y=1$ the set $E_1$ consists of the unit heads in the
tree and $H_*(1)=\sum_z\eta_zp_z$.

## 6. The cost of the retained heads

Sum (8) through $j<n$. By (6),
$$
 nH_*(y)-\sum_{j<n}F_j(y)
   =\sum_{v\in E_y}\frac yv\eta_{\Lambda(v)}\alpha r(v)
                      \min(n,k_v)+e_n(y),\qquad
 |e_n(y)|\le M H_*(y),                                         \tag{9}
$$
where $M$ depends only on $d,q$. Each error converges as
$n\to\infty$, by absolute summability in the strict count
and domination by the displayed series for $H_*$. Here
$\alpha\ge2/3$ and $r(v)\gg1$ are essential. Add $M H_*$
to the left side and call the result $u_n$. It is nonnegative
and has a limit $u$ in $[0,\infty]$ site by site.
The identity $u_{n+1}=H_*-f+Ju_n$ and Fatou give
$$
                   H_*+Ju\le f+u\le c'+u .
$$
When $\sum_z\eta_zp_z=m$ and the retained delay is finite,
$u(1)\le\sum_z\eta_zp_z t_z+2Mm$. The inequality propagates
finiteness to every child.

To return to $c$ put $D_*=\sum_{j<d}J^jc$, so
$c'=c+JD_*-D_*$. Choose $M_d$ with $D_*\le M_dW$, possible
since $c\le5$ and $W\gg1$. The function
$u'=u-D_*+M_dW$ is nonnegative and
$H_*+Ju'\le c+u'$. Set $h=H_*$ and $g=u'-a$ on units,
$h=0$ and $g=-\phi$ on leaves. This gives
$C(m)\le D(m)+O_{d,q}(1)$ whenever $D(m)$ is finite.

For the lower bound take all fractions one in (9) at one.
Since $F_j(1)=J^{j+d}c(1)$, $J^j c(1)\ll W(1)$ makes the
shift of the partial sum cost $O_d(1)$. Hence
$$
 \sum_{j<n}J^j c(1)=nA-\sum_z p_z\min(n,t_z)+O_{d,q}(1)
                   =\alpha\sum_{j<n}B_j+O_{d,q}(1),
$$
the second equality by (7). Taking all weights one at any
horizon in (1), or zero for $n=0$, proves
$C(m)\ge H(m)-O_{d,q}(1)$.

Finally for $0\le m\le A$,
$$
 D(m)=\sup_{n\ge0}
          \left(\sum_z p_z\min(n,t_z)-n(A-m)\right).
$$
Each retained allocation bounds this expression above by its
delay, since omitted mass is $A-m$. At $0<m<A$ take the
first integer cutoff whose cumulative mass reaches $m$, keep
everything below it, and keep the needed fraction at the
cutoff. That integer realizes equality. Use zero at $m=0$,
and monotone convergence at $m=A$. By (7) this supremum
agrees with $H(m)$ up to bounded error, also when infinite.
Now $p_z\asymp1/z$ gives (5) and completes the proof.
