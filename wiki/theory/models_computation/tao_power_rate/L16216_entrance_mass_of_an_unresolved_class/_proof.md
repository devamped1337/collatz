---
name: theory/models_computation/tao_power_rate/L16216_entrance_mass_of_an_unresolved_class/_proof
desc: |
  Count visitors below the ceiling. Distinct nonperiodic
  exterior parents have disjoint trees, and a periodic
  exterior parent has time for at most one lap.
tags: []
sources: []
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/models_computation/tao_power_rate/L16216_entrance_mass_of_an_unresolved_class/_proof

[[theory/models_computation/tao_power_rate/L16216_entrance_mass_of_an_unresolved_class/_index|..]]

***

For [[theory/models_computation/tao_power_rate/L16216_entrance_mass_of_an_unresolved_class/_index|L16216]]
retain the notation of
[[theory/models_computation/tao_power_rate/L16212_positive_entrances_at_tilted_minima/_proof|L16212]].
In particular $R_j(x)=xu_j(x)$, and $j(y)=\max(0,J(y)-1)$
is the common index for the parents of $y$.

## Mass at one unit

We have $R_j(y)\gg1$ uniformly in $j\ge0$ and odd $y$
prime to three. For large $j$ use
[[theory/models_computation/tao_power_rate/L16215_strict_arrivals_below_a_ceiling/_index|L16215]]
at $n=j$, $\lambda=1/16$, $\zeta=1/4$, class one modulo three,
and each $H$ with $|H-2j|\le\sqrt j$. Every path
contributes $3^j2^{-H}$ to $R_j(y)$ by multiplication of the
step ratios. The starts for distinct $H$ are disjoint since
the last site is odd and the count is fixed. Summing gives
the claim. At small $j$ choose odd parents prime to three
with gaps at most four. Indeed the two admissible gaps among
four consecutive positive integers give parents $v,4v+1$,
at most one divisible by three.

For a unit $y\in I_X$, the first admissible parent $v>X$
has $v\le4X+1$ by the same progression. Either it or $4v+1$
is prime to three. The contribution of that parent to
$$
 f_{I_X}(y)=\sum_{v>X:S v=y}b(v)u_{j(y)}(v)
$$
is $\gg1/X$. This already proves the initial lower estimate
at any $y$ for which $X/y$ is bounded.

## Many visitors before exit

Otherwise use the last assertion of L16215 with $u=\log_2(X/y)$
and $B+1$ in place of $B$. Each of $\gg_B X/y$ odd units
$x\in I_X$ reaches $y$ in at least
$u/\alpha+(B+1)\sqrt u$ odd steps without exit. At each
subsequent step
$$
                         S v+1\le(3/2)(v+1).
$$
Exiting from $y$ therefore takes more than
$\log_2((X+1)/(y+1))/r\ge(u-1)/r$ further steps.
For large $u$ these starts survive through $c_*u+B\sqrt u$.
Their initial masses give $\gg_B 1/y$ to their common class.

A unit congruent to three modulo four lies in $(2X/3,X]$,
since the gaps of the classes $7,11\bmod12$ are at most
eight. It exits immediately, so $A$ exists. Also $A\ll
X^{\log_3 2}$. Take the least odd $q\ge3$ with
$2\cdot3^{q-1}-1>X$. The unit $2^q-1$ has odd sites
$2^{q-i}3^i-1$ for $0\le i\le q-1$. If it lies above $X$
use $A\le X<2^q$ instead. Thus $\log_2(X/A)$ tends to
infinity, and the lower estimates apply with $y=A$.

## Many targets in one class

For each $y\in C^\times\cap(Y/2,Y]$ with $Y\le X$ we found
$\gg X/y$ unit visitors in $C$, using $y$ itself at bounded
ratio. All visits satisfy the strict lower height in L16215.
Thus one start can serve at most sixteen targets in this
octave by the span argument of
[[theory/models_computation/tao_power_rate/L16217_maximal_fractions_of_visitors/_proof|L16217]].
It follows that the number of these targets is
$O(Y\#C^\times/X)$. Sum over smaller octaves. For $Y>X$ the fraction
is at most its value at $X$. This proves the first
comparison. The second follows from $f_{I_X}(y)\gg1/X$ on
the units.

## Incoming parents of the same class

Let $z$ be an exit class's last site or a member of the
eventual cycle of a nonexiting class. All exterior parents
$v>X$ with $Sv\in C$ visit $z$. Two different nonperiodic
such parents have disjoint sets of visitors. Indeed, for a
path to go from one to the other it must leave the interval
again. This is impossible for a nonexiting class. Otherwise
the path passes through $z$ on the way out and returns to
$z$ after visiting the second parent, making it periodic.
There is at most one periodic exterior parent. On the cycle
through an outlet $z$, it must be the predecessor of the
first return to $C$ after that outlet.

Put $k=j(Sv)$. Then $k<\log_3 v$ since $Sv\le X<v$.
If $k=0$ then $Sv$ is one, as three has no parent. These
terms are confined to $W$ and sum to at most $w(1)=1\ll d(1)$.
For $k\ge1$ a multiple of three contributes zero.
For nonperiodic units $v$ we have $u_k(v)\le F_k(v)\ll d(v)$,
where $F_k$ is the odd first-visit reciprocal sum in L16217.

For a periodic unit $v$ let $p$ be its odd period, $G$ the
sum of the gaps on one lap, and $G_i$ the prefix sums from
$G_0=0$. Multiplication around the lap gives
$$
 (2^G-3^p)v=\sum_{i=0}^{p-1}3^{p-1-i}2^{G_i}
                       <2^G3^p/2 .
$$
The positive integer difference gives
$2^G/(2^G-3^p)\le1+3^p$, hence $v<9^p$. Thus $k<2p$ and
$u_k(v)\le F_k(v)+F_{k-p}(v)\ll d(v)$, taking negative
indices as zero. Each parent contributes at most $u_k(v)$.
Finite additivity over any finite set of nonperiodic parents
gives a sum $O(d(z))$. Taking the supremum and adding the
possible cyclic parent proves the claimed upper estimate.

## From the target to the least unresolved unit

In each unresolved class take $z$ to be its final site before
exit or any member of its eventual cycle. If $3\mid z$,
there is no odd parent of $z$. The class then consists of
$z$ alone and has zero incoming mass. Suppose $3\nmid z$.
Every positive
shortcut visitor to $z$ has odd part $v$ whose odd orbit
visits $z$. If $v<A$ and is prime to three, it reaches one
without exit and cannot so visit $z$. If $3\mid v$, necessarily
$v\ne z$ for a unit target. Now $Sv$ is a unit visiting $z$
and at most $2v$. Thus $\min P(z)\ge A/2$ for all the required
targets. The paper's `floor_theorem` in
`paper/parts/p05_non_reaching_orbits/sparse_values.tex` gives
$d(z)\ll_g A^{-g}$ by bounding even the supremum of the
initial visitor fractions. Now use $p_C(h)\le p_C(0)$.

## Using the stronger pair count

Use offset one in
[[theory/g2_divergence/L15440_weighted_projections_of_parity_windows/_index|L15440(d)]],
the visitor estimate with the pair count of part (a).
It gives $d(z)\ll A^{-0.094053}$ once the least visitor
exceeds an absolute threshold. If the least visitor is
bounded then $A$ is bounded, and $d(z)\le1$ suffices.
The single-class transfer is linear, so the exponent is
unchanged.
