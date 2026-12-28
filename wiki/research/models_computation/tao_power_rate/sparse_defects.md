---
name: research/models_computation/tao_power_rate/sparse_defects
title: Small reciprocal cost of defects
desc: |
  Finite changes move the defects of the indicator of visits to five
  above any cutoff with arbitrarily small reciprocal sum. The density
  cost and the leading term of fixed-shift disagreement stay positive.
tags: []
sources: []
created: 2026-12-24T09:07:50Z
updated: 2026-12-27T05:30:29Z
---

# Small reciprocal cost of defects

***

Use $T(2u)=u$ and $T(2u+1)=3u+2$ on positive integers. Write
$P(v)$ for the starts visiting $v$, including $v$ itself, and $d(v)$
for their natural density. A mark is a bounded real function $f$
whose defect $D f(x)=f(x)-f(Tx)$ has finite support.

For every $R\ge1$ and $\varepsilon>0$ there is a binary mark $f$
equal to $1_{P(5)}$ outside a finite set and zero through $R$, with
$$
 D f\ge0,\qquad
 \sum_x\frac{|D f(x)|}{x}<\varepsilon,\qquad
 \sum_x d(x)|D f(x)|=d(5).                                      \tag{1}
$$
For each fixed integer $k\ge1$ it satisfies
$$
 \lim_{X\to\infty}\frac{\sqrt{\log_2 X}}{X}
 \sum_{1\le x\le X}|f(x+k)-f(x)|
 =4L_{0,k}\sqrt{\frac{\gamma}{\pi}}\,d(5)(1-d(5))>0,           \tag{2}
$$
with $\gamma=1-\tfrac12\log_2 3$ and the shift constant of the
[[research/models_computation/tao_power_rate/minimum_pairs|fixed-shift law for minima]].
In particular the left side admits no uniform upper bound tending
to zero with the reciprocal cost, even for defects of one sign.

## Density on the predecessor tree

Call $v$ a unit if $3\nmid v$. By `landing_law` (d) and
`predecessor_density_bound` (b) in
`paper/parts/p01_one_random_start/landing_law_and_densities.tex`,
the densities exist and for an absolute $0<c\le1$ satisfy
$$
 d(v)\ge c/v\quad(3\nmid v),\qquad d(v)=0\quad(3\mid v).
$$
Indeed $1_{P(v)}$ has at most one defect, at $v$.

Take $a=5$ or $32$. Both paths reach $8$, then $4,2,1,2,\ldots$,
without returning to their starts or visiting each other's start.
Thus $P(5)$ and $P(32)$ are disjoint, and both have positive
density. In particular $0<d(5)<1$.

In $P(a)$ give a vertex $v$ the children $z$ with $Tz=v$.
Each vertex has at most two children and has a unique depth, the
number of steps to $a$, since $a$ never returns. No vertex is
periodic. Thus $P(v)$ is the disjoint union of $\{v\}$ and the
sets $P(z)$ of its children. In particular
$$
 d(v)=\sum_{Tz=v}d(z).                                         \tag{3}
$$
At a unit choose a child with probability $d(z)/d(v)$. This stays
on units, and the probability of following the path to a specified
unit descendant $u$ is $d(u)/d(v)$ by cancellation.

## Reaching a large value of $u d(u)$

Fix $A>1$ and choose an integer $m\ge1$ with $c(3/2)^m\ge A$.
Set $G=2\cdot3^{m+1}$. From any unit $v$ with $v d(v)<A$,
the chance of reaching a vertex $u$ with $u d(u)\ge A$ within
$G$ reverse steps is at least $\delta=c2^{-G}/A$.

To see this, choose $1\le g\le G$ such that
$$
 2^g v\equiv-2\pmod{3^{m+2}}.
$$
The powers of two cover the units modulo $3^{m+2}$. Indeed
$\nu_3(4^{3^j}-1)=j+1$ for $j\ge0$ by cubing, starting at
$4-1=3$. Hence four has order $3^{m+1}$ and two has even order
$2\cdot3^{m+1}$, the number of units.

The positive odd integer $u=(2^gv-1)/3$ reaches $v$ in $g$ steps
and satisfies $u\equiv-1\pmod{3^{m+1}}$. Put $z_0=u$ and
$z_{i+1}=(2z_i-1)/3$ for $0\le i<m$. Then
$$
 z_i+1=(2/3)^i(u+1)\equiv0\pmod{3^{m+1-i}}\qquad(0\le i\le m).
$$
Thus at each step the input is at least two and congruent to two
modulo three, giving a positive odd predecessor. The last site
$w=z_m$ is still a unit and $w<(2/3)^m u$. Since $P(w)\subseteq P(u)$,
$$
 u d(u)\ge u d(w)\ge cu/w\ge A.
$$
The path to $u$ has probability $d(u)/d(v)\ge cu^{-1}v/A\ge\delta$
since $u<2^G v$. This proves the assertion uniformly in $v$.

## A finite frontier

Start with all vertices at a common depth $b\ge1$ greater than
the depths of all members of $P(a)$ through $R$. Below each of
these vertices, including the vertex itself, stop each branch at
the first unit $u$ with $u d(u)\ge A$, or at depth $b+NG$ if
there is no such unit by then. This gives a finite frontier.
Every infinite branch hits it exactly once. Its total density
is $d(a)$ by repeated use of (3).

The successful vertices have reciprocal sum at most $d(a)/A$.
The other units have total density at most $d(a)(1-\delta)^N$,
by applying the preceding bound conditionally in each successive
block of $G$ steps. Their reciprocal sum is therefore at most
$d(a)(1-\delta)^N/c$. A multiple of three has only its doubling
as a child, since an odd step always lands at a unit. Replace
each such frontier vertex by a sufficiently distant doubling on
its branch. These finitely many replacements preserve the frontier
property and contribute arbitrarily little to the reciprocal sum.
Choosing $A$ first, then $N$, then the doublings gives a frontier
$F$ with $\sum_{u\in F}1/u<\varepsilon$.

Let $f_a$ indicate $\bigcup_{u\in F}P(u)$. The sets are disjoint
since no frontier vertex is an ancestor of another. Only the
finitely many vertices strictly before the frontier are omitted
from $P(a)$, and every included vertex has depth at least $b$.
Thus $f_a$ vanishes through $R$. At a frontier vertex its next
iterate lies outside the union. At every other included vertex
the next iterate stays inside, and any predecessor of an included
vertex is included. Hence $D f_a=1_F$. This proves (1) for
$f=f_5$ and the corresponding identities for $a=32$.

## What the pair law detects

Both applications of the pair law here use the finite-place
rational Subspace Theorem for the label law of
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]].
Apply `pair_mark_increment` and `neighbours_constants` in
`paper/parts/p02_two_starts/pair_law.tex` to $1_{P(5)}$.
The square of a binary difference equals its absolute value.
The variance is $d(5)(1-d(5))$ and the permanent disagreement
probability is asymptotic to
$2L_{0,k}\sqrt{\gamma/(\pi\log_2 X)}$ with $L_{0,k}>0$.
This gives (2) since changing finitely many values affects only
boundedly many summands for each fixed mark.

Even exact cancellation of the signed density sum is possible.
Put $q=d(5)/d(32)$ and $h=f_5-q f_{32}$. Then
$$
 \sum_x d(x)D h(x)=0,\qquad
 \sum_x d(x)|D h(x)|=2d(5),\qquad
 \sum_x |D h(x)|/x<(1+q)\varepsilon.
$$
By disjointness $h$ has mean zero and variance $d(5)+q^2d(32)$.
The same pair law gives (2) for the squared difference of $h$
with this variance in place of $d(5)(1-d(5))$.

Changing only $T(5)$ to $10$ makes $1_{P(5)}$ invariant since
$10$ reaches $5$. For the original map the marks in (1) retain
positive absolute density cost. As $R$ grows they converge
pointwise to zero, so taking that limit first gives zero in (2).
The positive limit takes $X$ to infinity first. The construction
leaves open whether exact invariance for the original map forces
the limit to vanish.
