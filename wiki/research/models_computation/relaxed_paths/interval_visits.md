---
name: research/models_computation/relaxed_paths/interval_visits
title: "How often can a path visit an interval?"
desc: |
  At the entropy exponent, a logarithmic factor makes the
  weighted sum of visits finite on distinct paths. A centered
  walk with a moving lower boundary gives the estimate.
tags: []
sources: []
created: 2026-12-27T00:03:59Z
updated: 2026-12-27T00:03:59Z
---

# How often can a path visit an interval?

***

For $T_\sigma(2v)=v$ and $T_\sigma(2v+1)=(3(2v+1)+\sigma)/2$,
$\sigma=\pm1$, take any segment of distinct integer departures.
Write $p=\log_3 2$ and $h=-p\log_2 p-(1-p)\log_2(1-p)$.
The number of visits to **any** interval of length $X\ge2$
is at most
$$
                         C X^h/(\ln X)^{3/2}.                   \tag{1}
$$
Here $C$ is absolute. In particular the sum of $|z|^{-h}$
over departures with $|z|>X$ is $O((\ln X)^{-1/2})$ by summing
(1) over octaves. The same bound applies to the members of
any forward invariant set on which the map is injective.

We give a proof valid for more general integer maps. It uses
the minimum and the endpoint of a centered walk. For comparison
[[theory/g2_divergence/L980_divergent_occupation_exponent/_index|L980]]
gives an explicit constant at exponent $h$ on a positive
divergent orbit. The stronger power bound in
[[theory/g2_divergence/L15440_weighted_projections_of_parity_windows/_index|L15440]]
uses a different argument and the hypotheses specified there.

## The general bound

Let $B\ge2$ be an integer. On residue $r$ modulo $B$ put
$$
       F(z)=(a_r z+b_r)/B,\qquad
       \gcd(a_r,B)=1,\qquad B\mid a_r r+b_r ,
$$
with integral coefficients. Put $v_r=\ln(|a_r|/B)$ and suppose
$\sum_r v_r<0<\max_r v_r$. There is a unique $t>0$ with
$\sum_r v_r e^{t v_r}=0$ by strict convexity of the sum of the
exponentials. Write
$$
                Z=\sum_r e^{t v_r},\qquad h_F=\log_B Z .
$$
Then $1<Z<B$. Bound (1) holds in $[-X,X]$ with $h_F$ in place
of $h$ and an implied constant depending on $F$. If all $v_r$
lie in one translate of a discrete additive subgroup of
$\mathbb R$, it holds on all intervals of length $X$ with a
constant independent of the location. Any two distinct
absolute slopes meet this last condition.

For the two shortcut maps the weights $e^{t v_r}/Z$ put
mass $p$ on the odd residue, since the weighted mean of the
log slope is zero. The entropy of these weights in base $B$
is $\log_B Z$ by the same zero mean. Thus $h_F=h$ in (1).

## A walk above a logarithmic boundary

Use independent increments of mean zero, bounded absolute
value, and positive variance. In this paragraph constants
may depend on the increment law, the same at each step.
For their partial sums $S_j$ starting at zero, fixed
$\alpha\ge0$, and any $b\ge0$,
$$
 \Pr\{S_j\ge-b-\alpha\ln(1+j),\ 1\le j\le m\}
       \ll_\alpha (1+b)m^{-1/2}.                              \tag{2}
$$
First take $\alpha=0$. Stop at exit from $[-b,\sqrt m]$
or at $m$, whichever comes first. The stopped value $V$
has mean zero and second moment equal to the variance of an
increment times the expected stopping time. This follows by
summing conditional increments of the walk and of its square.
If an increment has magnitude at most $L$, then
$-b-L\le V\le\sqrt m+L$, so its second moment is at most
$(b+L)(\sqrt m+L)$. The mean bounds the probability of upper
exit by $(b+L)/\sqrt m$. The expected stopping time divided
by $m$ bounds survival without exit.

For the moving lower boundary use the same upper barrier.
The probability that the stopping time $\tau$ exceeds $j$
is bounded by the flat estimate for length $j$ and depth
$b+\alpha\ln(1+j)$. By grouping $\tau$ into dyadic intervals,
$\mathbb E[\ln^s(1+\tau)]\ll_\alpha 1+b$ for $s=1,2$.
The negative part of $V$ is bounded by
$b+L+\alpha\ln(1+\tau)$, so its first two moments are
$O_\alpha(1+b)$ and $O_\alpha((1+b)^2)$. The positive part
has the same mean and is at most $\sqrt m+L$. For $b\le\sqrt m$
these estimates give $\mathbb E\tau\ll_\alpha(1+b)\sqrt m$
and the same two exit bounds as before. For larger $b$ the
claim is immediate. This proves (2) for either sign of the walk.

## Counting the words

Take $X=B^k$. Each word of $k$ residues determines one class
modulo $B^k$. Indeed on each prefix the difference of two
inputs with this prefix is multiplied by a unit numerator
over the indicated power of $B$. There are at most three
starts of one class in an interval of length $2X$.

Use the independent law of residues with weights $e^{t v_r}/Z$
and take increments $v_r$. Put $d_j=1+\min(j,k-j)$ for
$0\le j\le k$. Fix $\alpha>1/h_F$ and a large constant $A$.
Count the words satisfying
$$
                     S_j\ge -A-\alpha\ln d_j\quad(1\le j\le k).
$$
Split the word into three nearly equal portions. Restrict $S_k$
to $[-A+l,-A+l+1)$ for an integer $l\ge0$. The first portion
costs probability $O_A(k^{-1/2})$ by (2). Reading the last
portion backwards with negated increments, the sum at distance
$j$ is at least $-l-1-\alpha\ln(1+j)$. This costs
$O((1+l)k^{-1/2})$. Once these two independent portions are
fixed, the middle sum lies in a specified interval of length
one with probability $O(k^{-1/2})$. For this last assertion
choose two residues with distinct increments. Expose all
symbols except the choice between these two at the positions
occupied by either. Except for probability $O(1/k)$ by the
variance bound, there are linearly many such positions.
The unexposed sum is an affine image of a binomial variable
with fixed nonzero spacing. Use the maximal binomial mass.

Each word in the strip has probability at least
$e^{t(l-A)} Z^{-k}$. Summing the probability bounds divided by
this lower bound over $l\ge0$ gives $O_A(Z^k/k^{3/2})$ words.

## The remaining sites

For a first failure at $j$, the sum $S_j$ is below its boundary
by at most $\max |v_r|+\alpha\ln 2$. For the residues
$r_0,\ldots,r_{j-1}$ the image is
$$
 F^j(z)=\frac{\prod_{i<j}a_{r_i}}{B^j}
   \left(z+\sum_{i<j}\frac{B^i b_{r_i}}{\prod_{\ell\le i}a_{r_\ell}}\right).
$$
The sum after $z$ is $O_F(B^j)$. In the centered case the image
therefore lies in a centered interval of radius
$C_F X e^{-A}d_j^{-\alpha}$. For the translated bound, $S_j$
lies in an interval of bounded length in one translate of
the discrete subgroup. There are only $O_F(1)$ slopes including
signs. For each slope the images lie in one interval of length
$C_F X e^{-A}d_j^{-\alpha}$. The constants here are independent
of $A$ and the translation.

Omit the last $k$ departures on a finite segment. For fixed
$j$ the remaining images are distinct and still belong to the
set being counted. Write $W_k$ for the count at scale $B^k$,
taking the supremum over positions in the translated case. Put
$$
 m_j=\left\lceil\log_B(C_F B^k e^{-A}d_j^{-\alpha})\right\rceil .
$$
For all sufficiently large $k$, $k/2\le m_j<k$ once $A$ is
chosen large. We have
$$
          W_k\le k+O_{F,A}(Z^k/k^{3/2})+O_F(1)\sum_{j=1}^k W_{m_j}.
$$
Under the induction hypothesis $W_i\le D Z^i/i^{3/2}$ at smaller
positive indices, the last term divided by $D Z^k/k^{3/2}$ is
bounded by a constant times
$e^{-Ah_F}\sum_{d\ge1}d^{-\alpha h_F}$. Make this less than
$1/2$ by choosing $A$. A fixed $D$ handles the first two
terms and the finitely many initial indices. Rounding up to
the next power of $B$ completes the proof.

## Scope

This is a research argument. The counting exponent comes
from the zero-mean choice of weights. It need not be optimal
for the integer map. The bound permits paths visiting
arbitrarily many different scales.
