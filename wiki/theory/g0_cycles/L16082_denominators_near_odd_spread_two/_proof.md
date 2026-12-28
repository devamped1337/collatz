---
name: theory/g0_cycles/L16082_denominators_near_odd_spread_two/_proof
desc: |
  Count real paths from an exact boundary point. A
  logarithm estimate separates choices at large minima.
  For the positive sign an odd determinant rules out
  two short returns from opposite ends.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g0_cycles/L16082_denominators_near_odd_spread_two/_proof

***

We prove [L16082](_index.md) using
[[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700(a)]]
with its stated inputs. Write $\log=\log_2$. The arithmetic
estimate is
$$
 |h\ln2-l\ln3|>2^{-53}l^{-79/19}
 \qquad(h\in\mathbb Z,\ l\in\mathbb Z_{\ge1}).                \tag{1}
$$

## 1. Words on a lap and in a real interval

A nonzero cycle has an odd step, since repeated halving cannot
return a nonzero number. Positive sites stay positive and zero
is fixed, so the sign $\sigma$ is constant. At each step the
odd denominator can only lose factors. It must stay fixed and
be prime to three, as an odd step would cancel a factor three.
Number the absolute odd sites cyclically as $x_i=y_i/b$,
where $y_i$ are distinct positive odd integers. With $e_i\ge1$
the number of shortcut steps to the next odd site, we have
$$
 2^{e_i}x_{i+1}=3x_i+\sigma,\qquad
 A=\sum_i e_i,\qquad
 \Delta=A\ln2-K\ln3=\sum_i\ln(1+\sigma/(3x_i)).                \tag{2}
$$
For the negative sign $3M-1\ge2M$, so $M\ge1$. Thus
$|\Delta|\ll K/M$ for either sign. We only need $X/M\le3$.
By (1),
$$
 X\ll K^{98/19}.                                               \tag{3}
$$

Iteration of $2^{e_i}y_{i+1}=3y_i+\sigma b$ along any $t$
gaps of total $E$ determines the last numerator modulo $3^t$
and the first modulo $2^E$. Indeed the two endpoint
coefficients are $2^E$ and $3^t$, respectively, each invertible
modulo the other. Thus the lap gives $K$ different words
whenever $3^t>bX$ or every such $2^E>bX$.

For an upper bound allow real paths in $[M,X]$, with any
positive integral gaps subject to (2). For a fixed word each
site is increasing affine in the first. The possible first
values form a closed bounded interval if nonempty, and at
either endpoint at least one of the $t+1$ site constraints
is tight. Count the words by choosing that date, choosing
$M$ or $X$, then building two paths, backward and forward,
from this exact value. In each direction the current path
determines the current real site. The ratios of largest to
smallest possible powers of two are bounded by
$$
 \frac{X}{M}\quad\text{forward},\qquad
 \frac{3X+\sigma}{3M+\sigma}\quad\text{backward}.               \tag{4}
$$
These bounds follow by varying only the unknown neighbor.

## 2. A growing minimum

For (b) take $t=\lceil\log_3(bX+1)\rceil$. Both ratios in
(4) are eventually below four. At a choice of two gaps the
two child sites have ratio two forward, and their values
of $3x+\sigma$ have ratio two backward. Thus in either
direction the larger child is twice the smaller up to $O(1)$.
Since both belong to $[M,(2+\epsilon)M]$, each child satisfies
$$
 \min_{u\in\{0,1\}} |\ln(x/M)-u\ln 2|\ll\epsilon+1/M .
$$
Take two such choices on one path, $l>0$ dates apart.
Between their child sites apply (2) in chronological order,
also when building backward. The $l$ real logarithmic
corrections have total magnitude $O(l/M)$. Absorbing
the difference of the two endpoint integers into the total
gap gives
$$
 |h\ln2-l\ln3|\ll\epsilon+l/M
$$
for an integer $h$. By (1) either $\epsilon\gg l^{-79/19}$
or $l/M\gg l^{-79/19}$. Hence $l\gg L$.

A binary tree with at most $r$ branches along each path
has at most $2^r$ leaves, by contracting forced edges.
Counting only paths reaching the required depth, each of
the two trees has at most $1+O(t/L)$ choices per path.
Consequently for an absolute $C$,
$$
 K\le C(t+1)2^{Ct/L}.
$$
Since $t\ge1$, this gives $1+K/L\le(1+2Ct/L)2^{Ct/L}$
and $t\gg L\log(1+K/L)$. The function
$u\mapsto u\log(1+K/u)$ increases on $u>0$, by differentiation.
Evaluating at $\min(L,\sqrt K)$ shows the bound divided by
$\log K$ tends to infinity. Now (3) gives
$t\ll1+\log b+\log K$, proving (b).

In (c), bounded $|\Delta|$ gives $A\asymp K$ as $A\to\infty$.
All summands in (2) have one sign and absolute value at
least $1/(3X+1)$, so $X\gg K$. By the upper bound on
$X-2M$ this gives $M\gg K$ and $\epsilon\ll1/K$. Now
$L\gg K^{19/98}$. Apply (b) and the same monotonicity
to obtain (c).

## 3. Reduction for the positive sign

Write $m=\min_i e_i$ and take
$t=\lceil\log(bX+1)/m\rceil$. This length identifies starts.
All real gaps feasible in the interval are at most $5m$.
Indeed all powers lie between $(3M+1)/X$ and $(3X+1)/M$,
of ratio at most nine. One such power is $2^m$.
In particular $A\le5mK$.

Equality $X=2M$ is impossible for odd numerators. If $X<2M$,
both extensions are forced by (4), giving $K\le2(t+1)$.
For $K\ge8$,
$$
 \log(bX+1)>m(t-1)\ge mK/4\ge A/20.
$$
For $K<8$, the inequality $2^mM\le3X+1\le6M+1$ gives
$b\ge1/M\ge2^m-6$ with $m\ge A/35$. Together with (3)
these estimates give $\log b\gg A$, as required when $H=A$.

Suppose $X>2M$. The integer $b(X-2M)$ is positive, hence
$\log b\ge H-\log M$. If $H\ge A^{1/100}$, (3) gives
$\log b\gg H$, enough since $\log A/\log H\le100$.
In the remaining range take
$$
 H=\log(1/\epsilon)< A^{1/100},\qquad
 \log b\le H\log A/\log H,
$$
as larger denominators already suffice. We have $H\to\infty$.
By (2), $A/K\le\log(3+b)$ since $x_i\ge1/b$. Thus eventually
$$
 K>A^{98/100},\qquad t=O(A^{2/100}),                           \tag{5}
$$
using (3) in the second estimate.

If $M\ge2^{H/2}$, then $L\ge2^{19H/196}\ge H$ eventually.
Part (b) gives $\log b\gg H\log(1+K/H)\gg H\log A$.
Otherwise $3\epsilon M<1$ eventually. The backward ratio
in (4) is now below two. The forward tree is at most binary.

## 4. Opposite endpoints

Use $z=x/M$, $c=1/M$, so $2^e z'=3z+c$ and
$1\le z\le2+\epsilon$. At a branch the two children have
ratio two, hence are within $\epsilon$ of 1 and 2 respectively.
If $H<48m$, the bound $K\le2(t+1)2^t$ and (5) give
$t\gg\log A$, so $\log(bX+1)>m(t-1)\gg H\log A$.

For $H\ge48m$ put $d=\lfloor H/(24m)\rfloor$. In any
subtree of depth at most $d$, at most one child of a
branch can have a further branch in the subtree. Otherwise
from each child follow a path to a child of that further
branch. Both paths have lengths $1\le l\le d$ and connect
sites within $\epsilon$ of endpoints $u,v\in\{1,2\}$.
Their initial endpoints differ.

On one path write $E_j$ for the cumulative gap through
$j$ steps, with $E_0=0$, and put $E=E_l$. Then
$$
 2^E z_l=3^l z_0+cC,\qquad
 C=\sum_{j=0}^{l-1}3^{l-1-j}2^{E_j},\qquad
 N=2^E v-3^l u .
$$
Here $C$ is odd and $0<C<3^l2^{5md}\le2^{7md}$.
Also $N\equiv u\bmod2$ and
$|N-cC|\le2\epsilon\,2^{5md}$. For the two paths
$N_1 C_2-N_2 C_1$ is odd, yet has absolute value at most
$4\epsilon\,2^{12md}\le4\cdot2^{-H/2}<1$ for large $H$.
This proves the assertion.

Thus at each depth of such a subtree at most one node
can branch, by considering the last common ancestor of
two branching nodes. There are at most $d+1$ leaves.
Applying this to consecutive blocks, including any final
shorter block, gives
$$
 K\le2(t+1)(d+1)^{1+t/d}.
$$
By (5) and $d\le H<A^{1/100}$, the product
$2(t+1)(d+1)$ costs at most $(3/100)\log A+O(1)$ bits.
Hence $t\gg d\log A/\log(d+1)$. Since $md\ge H/48$,
$$
 \log(bX+1)>m(t-1)\gg H\log A/\log H.
$$
In both forward counts we can discard $O(\log A)$
by (3), since $H/\log H\to\infty$. This proves (a).
