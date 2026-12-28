---
name: research/models_computation/tao_power_rate/paradoxical_octaves
title: Paradoxical starts in every large octave
desc: |
  An escaping odd unit z forces at least a constant times X/z²
  odd paradoxical starts in [X,2X] sharing one endpoint beyond z.
  If every orbit is bounded, paradoxical starts have density zero.
tags: []
sources: []
created: 2026-12-24T08:33:00Z
updated: 2026-12-24T08:33:00Z
---

# Paradoxical starts in every large octave

***

Use $T(2u)=u$, $T(2u+1)=3u+2$ and let $S$ take an odd site
to the next odd site. Put $\alpha=\log_2 3$. Call an odd $x$
paradoxical if for some $t\ge1$ with $q$ odd departures,
$$
                    q\alpha<t,\qquad T^t x\ge x .
$$
Count starts once, allowing earlier descent. Write $P(X)$ for
their count in $[X,2X]$.

Suppose the orbit of an odd $z$ prime to three escapes to
infinity. For all sufficiently large $X$ depending on $z$,
$$
                          P(X)\gg X/z^2 .                       \tag{1}
$$
The implied constant is absolute. The starts counted in this
lower bound all visit $z$ and end their paradoxical segments at
one common odd site strictly above their starts. The lengths
may differ. For an escaping odd multiple of three apply (1) at
$Sz\le 2z$, obtaining the same order of lower bound with a
visit to $Sz$.

Conversely, if all orbits are bounded then $P(X)=o(X)$. Thus
$\liminf_{X\to\infty}P(X)/X=0$ characterizes boundedness, since
an unbounded orbit cannot repeat and hence escapes. This tests
the escaping case of the
[[research/models_computation/tao_power_rate/minimum_increments|permanent minimum question]].
A nontrivial cycle would still need separate exclusion.

## Strict arrivals in a central duration range

Fix a small tilt $\sigma>0$ as in the
[[research/models_computation/tao_power_rate/finite_survival|head sum (3) and arrival weights]].
For a segment from $x$ of length $t$ write
$$
 B_t(x)=\sum_{0\le i<t:\ T^ix\ {\rm odd}}
                  \log_2(1+1/(3T^ix)).
$$
With $q$ odd departures we have
$\log_2(T^t x/x)=q\alpha-t+B_t(x)$.
A strict arrival at $a$ has $T^h x=a$ and
$T^i x>2^{\sigma(h-i)}a$ for $0\le i<h$. Summing the geometric
bound on the reciprocals gives
$$
          B_t(x)\le C_\sigma 2^{-\sigma(h-t)}/a
                         \qquad(0\le t\le h).                   \tag{2}
$$

Let $K_{a,r}(h)$ sum $a/x$ over strict arrivals from odd $x$
with $r$ odd departures in $h$ steps. Include the empty arrival.
By the arrival estimates above, for any odd target,
$$
 K_{a,r}=\sum_{i=0}^r E_{a,i}*p_{r-i},\qquad
 \sum_{i,b:\ b\ge u}|E_{a,i}(b)|\ll(1+u)^{-8}.
$$
Here $E_{a,i}$ is supported on $b\ge i$, its total sum over
$i,b$ is $\kappa_a$, and $p_r$ is the law of a sum $H_r$ of
$r$ independent gaps of law $2^{-g}$ for $g\ge1$.
For $3\nmid a$ we have $\kappa_a\gg1$.

Uniformly for $|h-2r|\le 3\sqrt r$ as $r\to\infty$,
$$
 K_{a,r}(h)=\kappa_a p_r(h)+o(r^{-1/2}),\qquad
 p_r(h)\asymp r^{-1/2}.                                      \tag{3}
$$
Indeed $p_r(h)=2^{-h}\binom{h-1}{r-1}$. Stirling's formula
gives $(4\pi r)^{-1/2}\exp(-(h-2r)^2/(4r))(1+o(1))$ in any
fixed central range. Thus $p_{r-i}(h-b)/p_r(h)=1+o(1)$
uniformly for $i\le b\le r^{1/4}$. The remaining convolution
costs $O(r^{-2})$ by the absolute tail.

## One endpoint for the whole interval

The [[research/models_computation/tao_power_rate/tail_minimum_deficit|rotation count for dyadic multiples]]
varies the number of initial halvings. Here we vary the odd
depth of a strict arrival. Choose a large fixed integer $M$ and
$g\in\{M,M+1,M+2,M+3\}$ such that
$$
                     a=(2^g z-1)/3
$$
is integral and prime to three. Two exponents give integrality
by parity and their powers of two differ by a factor four, so
at most one gives $2^g z\equiv1\pmod9$. Then $a$ is odd,
$Sa=z$, and $a\asymp z$. Take $M$ large enough that
$C_\sigma/a\le1/8$ in (2).

Write $y_j=S^j a$ and let $G_j$ be its shortcut duration from
$a$. The values
$$
                    v_j=a\,2^{j\alpha-G_j}
$$
tend to infinity. Indeed $B_{G_j}(a)$ is bounded since the
orbit has no repetitions and its odd sites have summable
reciprocals, by the shell argument in the
[[research/models_computation/tao_power_rate/tail_minimum_deficit|proof of (2) for simple paths]]
applied from the least odd site, with a finite prefix added.
Now $v_j=y_j 2^{-B_{G_j}(a)}$. Each successive ratio of $v_j$
is at most $3/2$. Take the first $j$ with $v_j\ge 6X/5$, so
$j\ge2$ for large $X$ and $v_j\le9X/5$.

Put $R=\log_2(v_j/a)/(2-\alpha)$. For integers $|r-R|\le\sqrt R$
choose
$$
 h=\lceil(r+j)\alpha\rceil-G_j,\qquad
 d=\lceil(r+j)\alpha\rceil-(r+j)\alpha .
$$
Retain $0<d<1/(8z)$. There are $\gg\sqrt R/z$ choices for
large $X$ by irrational rotation, uniformly in the initial
phase. Indeed split into blocks of a fixed convergent denominator
$q\ge 48z$ and use the error at most three per block from the
rotation count above. Since $h-2r=(2-\alpha)(R-r)+d$, (3)
applies.

Every such strict arrival followed by the path to $y_j$ has
coefficient $2^{-d}<1$. Also
$$
          x=v_j 2^{d-B_h(x)},\qquad
          y_j=v_j 2^{B_{G_j}(a)}.
$$
Thus $X<x<2X$ since $(6/5)2^{-1/8}>1$ and
$(9/5)2^{1/8}<2$. The departure at $z$ gives
$B_{G_j}(a)\ge\log_2(1+1/(3z))\ge1/(4z)>d$, so $y_j>x$.
Strictness makes the arrival the first visit to $a$, hence
different choices of $r$ give disjoint starts. Each weight
$a/x$ is at most $a/X$. Summing (3) gives at least a constant
times $(X/a)(\sqrt R/z)/\sqrt R$ starts, proving (1).

## A finite deadline and a common endpoint

In (1) there are $\gg\sqrt{\log_2 X}/z$ distinct pairs of
total odd count and duration, each with
$\gg X/(z\sqrt{\log_2 X})$ starts. All durations are within
$O(\sqrt{\log_2 X})$ of $G_j+2R$. Since
$j\ge\log_2(v_j/a)/(\alpha-1)$ and $G_j\ge j$, they are
at least
$$
       \left(\frac{2}{2-\alpha}+\frac1{\alpha-1}-o(1)\right)
                          \log_2 X .
$$

For a finite upper deadline take $t\le\lfloor X^{0.89926}\rfloor$.
Indeed the odd sites through $y_j$ are $O_a(X)$ by the choice
of the first crossing and boundedness of $B_{G_i}(a)$. The
intervening even sites are at most twice the preceding odd
site. This segment has distinct shortcut sites. Apply
[[theory/g2_divergence/L14393_dense_visits_with_capped_corrections/_index|the contained segment bound of L14393]]
with zero corrections to get $G_j=o(X^{0.89926})$.
This uses the finite-place rational Subspace Theorem and the
order-six four-point bound there. The initial strict arrival
takes only $O(\log_2 X)$ steps. For an elementary alternative
one may take $t\le\lfloor X^{0.98}\rfloor$, by the
[[research/models_computation/tao_power_rate/optimal_segments|simple path count with exponent 0.97]].

Thus in the boundedness criterion one can use the largest number
of distinct starts sharing a single odd endpoint by the given
deadline. The endpoint may depend on $X$. The upper bound in
the bounded case below counts even unrestricted endpoints.

## Bounded orbits

Cut each odd $x\in[X,2X]$ at the earliest minimum of
$2^{\sigma h}T^h x$. This gives a strict arrival at an odd head
$a$, meaning $2^{\sigma i}T^i a\ge a$ for every $i\ge0$.

For each $a$ the sum of $a/x$ over these starts is $O(1)$
uniformly in $X,a$. Indeed $h-r\alpha=\log_2(x/a)+B_h(x)$
lies in an interval of fixed length by (2). For any interval
$I$ of that length,
$$
              \sum_{r\ge0}\Pr(H_r-r\alpha\in I)\ll1.
$$
After the first hit, a return $k$ steps later requires a fresh
sum $H_k-k\alpha$ at most the interval length. This probability
decays exponentially by the positive drift $2-\alpha$ and the
exponential moment bound. Apply this estimate to the translates
of $I$ by $i\alpha-b$ in the convolution for $K$, then sum
$|E_{a,i}(b)|$. By the head sum (3) in the finite survival
bounds, heads above $A$ therefore account for $O(XA^{-\delta})$
starts for some $\delta>0$.

In fact no sufficiently large start has a paradoxical segment
ending before the cut, even on escape. If $t<h$ and $T^t x\ge x$,
then $h-t\ge\log_2(x/a)$ since $T(u)\ge u/2$. Thus (2) gives
$B_t(x)\ll x^{-\sigma}a^{\sigma-1}\le x^{-\sigma}$ up to a
constant independent of $a$.
A paradoxical segment would require
$$
                  0<t-q\alpha\le B_t(x).
$$
But $t<h\le\log_2(2X/a)/\sigma$, and
[[theory/g1_tower/L328_rhin87_effective_measure/_proof|the irrationality bound of L328]]
for $q\ge1$ (trivial for $q=0$) gives
$t-q\alpha\gg (1+\log_2 X)^{-13.3}$ for positive deficit.
This excludes all such segments for large $X$.

For a bounded orbit with $a\le A$, no endpoint at or after the
cut can reach $X$ once $X$ exceeds the maxima of the finitely
many bounded orbits from heads through $A$. Let $X$ tend to
infinity and then $A$ tend to infinity. This gives $o(X)$
paradoxical starts on bounded orbits even if others escape.

The lower bound (1) uses starts that have already fallen below
their initial values by the time they reach $a$. Estimates
restricted to the first descent do not supply the missing
upper bound for these segments.
