---
name: theory/models_computation/tao_power_rate/L15542_threshold_counts_of_inverse_maxima/_proof
desc: |
  Confine all simple paths above a fixed cost to the forward
  images of a finite set. On an escaping ray a single source
  at the largest qualifying level gives the exact count.
tags: []
sources: []
created: 2026-12-26T11:30:55Z
updated: 2026-12-26T11:30:55Z
---

# theory/models_computation/tao_power_rate/L15542_threshold_counts_of_inverse_maxima/_proof

***

For [[theory/models_computation/tao_power_rate/L15542_threshold_counts_of_inverse_maxima/_index|L15542]]
we first bound the cost on a path with no repeated site. We
use only the two shortcut branches and the unit condition.

## 1. Computing the maximum

Multiplying the step equations on a path of $k$ odd returns
and total gap $H$ from $x$ to $y$ gives
$$
 \exp\left(\sum_{i=0}^{k-1}d(S^ix)\right)
     =\frac{2^H y}{3^k x}.
$$
Thus maximizing the cost is equivalent to maximizing the
affine offset $y-3^k2^{-H}x$. At a unit $y$ the predecessors
in $U$ are precisely
$$
 z=(2^g y-1)/3,\qquad g\ge1,\qquad 2^g y\equiv4,7\pmod9.
$$
The quotient is then a positive odd unit. For residues
$1,2,4,5,7,8$ modulo nine the least gaps are respectively
$2,1,2,3,4,1$. Composing the last edge gives
$$
 M_k(y)=\max_g 2^{-g}(1+3M_{k-1}(z)),\qquad
 0\le M_k(y)\le(3/2)^k-1.                                    \tag{4}
$$
For induction the numerator is at most $3(3/2)^{k-1}-2<2^k$.
The strict inequality starts at $k=1$ and the bound on the
left changes by $a\mapsto3a/2+1$. Thus $g\ge k+4$ gives less
than $1/16$, while some gap through four gives at least that.
This proves finite attainment and the bound in (4).

Each reversal consumes one ternary digit, leaving a digit for
the last unit check. The offsets of a fixed word depend only
on its gaps. Hence $M_k$ on units depends only on $y$ modulo
$3^{k+1}$. Prepending a predecessor increases the cost strictly,
so $L_k(y)$ increases with $k$. In particular $B_k(t)$ is
increasing in $k$ and finite since
$$
 L_k(y)>t\quad\Longrightarrow\quad
             y<\frac{(3/2)^k-1}{1-e^{-t}}.                    \tag{5}
$$

The cycles in the second term of (2) can be found without
using a conjectured bound on their size. For a return of
length $r\ge1$ and total gap $H$ the offset is
$y(1-3^r/2^H)>0$. Thus $2^H>3^r$ and
$$
              y\le ((3/2)^r-1)\frac{2^H}{2^H-3^r}.
$$
Use the least integer $H$ with $2^H>3^r$ for an upper bound
depending only on $r$. Test every unit through it and keep
the least return period, counting a cycle once. The test
$\lambda_C>t$ compares $\prod_{y\in P_C}(1+1/(3y))$ with
$(e^t)^{p_C}$. Both this and the path comparisons are exact
over the rationals for rational $e^t$.

## 2. A uniform bound on simple paths

Take $Y\ge2$ and $h=\lfloor\log_2 Y\rfloor$. Among positive
starts through $Y$ there are $O(Y^{1-\eta})$ distinct images
under $T^h$ for some absolute $\eta>0$. Indeed, a word of $h$
parities with $a$ odd departures gives an affine map of slope
$3^a/2^h$, so all starts with this word agree modulo $2^h$.
Each word occurs at most twice in the range. Words with
$a>3h/5$ number at most $2^{h H_2(3/5)}$, where
$H_2(q)=-q\log_2q-(1-q)\log_2(1-q)$. Give each position odd
probability $3/5$ independently. Each counted word has
probability at least $2^{-h H_2(3/5)}$. The other words have
endpoints below
$$
                       3^{3h/5}(Y/2^h+1).
$$
In fact the additive contribution from step $i$, indexed
from one, is at most $3^a2^{i-1-h}$. Both exponents are below
one since $3^3<2^5$ and $H_2(3/5)<1$.

On any finite shortcut segment of distinct sites, discard
the last $h$ sites. The remaining images at time $h$ are
distinct. Thus the whole segment has $O(Y^{1-\eta})$ sites
through $Y$, absorbing the discarded positions. We also
have this bound on the union of one infinite forward path
in each of any selected escaping components and the full
cycle of each selected cyclic component. On this union
$T^h$ is injective, since it acts by translation on each
ray and by permutation on each cycle, in disjoint components.

Summing $d(x)\le1/(3x)$ over odd departures on dyadic
intervals gives cost $O(B^{-\eta})$ for the departures
above $B\ge1$ in either case, uniformly in the selection.
In particular the full cost on each simple segment is bounded
by an absolute constant. Taking finitely many components,
choosing a unit start in each escaping one, and then taking
the suprema gives $\sum_E\ell_E+\sum_C\ell_C<\infty$.

## 3. The last qualifying level

Fix $t>0$. If a shortcut site on an incoming path of $n$
odd returns repeats, a whole cycle fits between visits.
The terminal unit is then periodic with odd period at most
$n$. Hence every path to a site of $A_n(t)$ at that depth
is simple. Choose $B$ so the tail in §2 is less than $t$.
Every path witnessing membership must visit a unit through
$B$ at a departure. All possible targets, at every depth,
therefore belong to the forward orbits of a single finite
set.

On any fixed finite set membership in $A_n(t)$ stabilizes.
Periodic points are eventually removed and at all other
points only the increasing comparison $L_n(y)>t$ is needed.
This handles cyclic components, since the forward orbits
of the finitely many small units there are finite as sets.

In each escaping component meeting the small set choose one
of its units $z_0$ and put $z_k=S^kz_0$ for $k\ge0$. All the
small-unit paths there eventually join this ray. Outside
the ray only finitely many sites remain to consider. To each
unit $x$ in the component assign its integer level $j(x)$
by
$$
                S^i x=z_{i+j(x)}\quad\text{for all large }i.
$$
Indeed, a meeting under $T$ gives a common odd site by
continuing to the next odd if necessary. The ray has no
repeat, so the level is unique and $j(Sx)=j(x)+1$.

Write $D(x)=\sum_{i\ge0}d(S^ix)$. If $\ell_E\le t$ no
finite path in $E$ qualifies. Otherwise some $D(x)>t$.
Each such $x$ visits a small unit, so $j(x)$ is bounded
above by the largest level of those small units. Let $J$
be the greatest level with $D(x)>t$ and choose **one** such
$x$ there. There is $K> \max(0,J)$ so that for every $k\ge K$
this $x$ reaches $z_k$ after $k-J$ returns with cost above $t$.
Prepending predecessors gives all longer lengths. Conversely
a qualifying path to $z_k$ of length $n$ has source of level
$k-n$ with $D>t$, forcing $k-n\le J$. Thus for every $k\ge K$
and every $n\ge0$,
$$
                  z_k\in A_n(t)\quad\Longleftrightarrow\quad
                  k\le n+J .
$$
The growing part has $n+J-K+1$ sites for all large $n$.
Only finitely many components meet the small set. Adding
the stabilized finite part proves (1) and the description
of each new site.

## 4. The witness at every depth

For $n\ge1$ and $t\ge2^{-n}$,
$1-e^{-t}\ge 2^{-n}/(1+2^{-n})\ge2^{-n-1}$. Thus (5)
places $B_{n+1}(t)$ below $3^{n+1}<Q_{n+1}$. At such a
threshold
$$
                  W_n(t)=|A_{n+1}(t)\setminus A_n(t)|.
$$
A site passing the longer return test also passes the
shorter one. For each fixed $t>0$ this applies eventually,
so (1) gives the assertion for $W_n$. The cycle sum
stabilizes since $\sum_C\ell_C<\infty$ and every contributing
cycle costs more than $t$.

At **any** $t>0$, if an escaping component meets $B_n(t)$,
follow the orbit of such a site to its last visit $y$ there.
This exists by finiteness and nonrepetition. Appending one
edge to a maximizing path gives
$$
                 L_n(Sy)\le t<L_n(y)+d(y)\le L_{n+1}(Sy).
$$
The new site cannot be periodic. At $t\ge2^{-n}$ it lies in
the list, yielding one witness per such component. For a unit
$x$ with $d(x)>t$ the first image $Sx$ is already in $B_n(t)$
since $L_n(Sx)\ge L_1(Sx)\ge d(x)$.

If any start escapes, fix a unit on its path. At every
sufficiently late pair in (3) this same unit forces a
crossing. An extra cycle likewise forces the cycle term
eventually, since it has finite period and positive mean.
Conversely, under full convergence $J(t)=0$ for every fixed
$t>0$. Take $t_i=\ln(1+1/i)$ and choose successively larger
$n_i$ with $2^{-n_i}\le t_i$ and $J_{n_i}(t_i)=0$.
