---
name: research/models_computation/relaxed_paths/survival
title: "Can one sum of paths from one distinguish all three outcomes?"
desc: |
  Sum the weights of relaxed paths from one that have yet to
  return. Universal return gives a zero limit, escape alone a
  positive finite one, and another cycle exponential growth.
tags: []
sources: []
created: 2026-12-27T00:30:06Z
updated: 2026-12-27T00:30:06Z
---

# Can one sum of paths from one distinguish all three outcomes?

***

Use $U(z)=3z+1$, $D(z)=z/2$ for even $z$, with the ordinary rule
taking $D$ whenever possible. A change takes $U$ instead at an
even $z$. Count individual operations, including each halving.

Fix **any** full-support probability law $\nu$ on the positive
integers. For example take $\nu(j)=2^{-j}$. Start at one. Take
every relaxed path of length $n$ that has yet to return to one,
assign ordinary edges weight one, and weight a change at $2j$
by $\nu(j)$. Multiply along a path and sum over paths. Call
the result $S_n$. This is a single finite sum from a single
fixed start, with no ordinary end condition.

## The three limits

Assume the [[../library/astra_2026_relaxed_collatz_conjecture/theorem_1_1|relaxed reachability theorem]]
at its stated partial verification status. Then
$$
 \lim_{n\to\infty}S_n =
 \begin{cases}
  0 & \text{if all positive integers visit one},\\
  c_\nu\in(0,\infty)&\text{if some escape and there is no other cycle},\\
  +\infty & \text{if there is another cycle}.
 \end{cases}                                                      \tag{1}
$$
In the last case $\liminf S_n^{1/n}>1$. In the first two cases
even the total variation obeys
$$
             \sum_{n\ge0}|S_{n+1}-S_n|\le 2/\nu(3)-1 .
$$
Any fully supported summable weights of total mass less than
one on the even inputs prime to three give the same classification.
Use the gap between that mass and one in place of $\nu(3)$
in the estimate. There is no estimate here for the
date of the last large variation.

## Ordinary stretches

First suppose there is no other cycle. Index a path by its finite
list of changes, by recording their inputs in order. Between
changes the rule is ordinary. The walk from one cannot meet a
multiple of three. Also no ordinary stretch visits the same input
twice before a return to one. This includes the first stretch,
on which we start at one and stop on returning.

Thus a list specifies at most one prefix through its last change.
After that change follow the ordinary path up to the first visit
to one, or forever. Include the empty list starting at time zero.
For a valid list $L$ let $b(L)$ be the product of its weights.
Let $I(L)$ be the integer interval starting just after the last
change, measured by the total number of steps so far, and ending
just before the next visit to one. Use zero for the beginning
of the empty list. An infinite interval means the ordinary
continuation escapes. At every date
$$
                    S_n=\sum_L b(L)\,{\bf1}_{n\in I(L)}.         \tag{2}
$$
The sum of weights of all choices for the next change after
any prefix is at most $1-\nu(3)$, since the even inputs are
distinct and none is six. Hence lists of length $k$ have total
weight at most $(1-\nu(3))^k$. The total mass in (2) is at
most $1/\nu(3)$. Each interval indicator has variation at most
two, and the first has variation one. This proves the stated
bound. Passing to the limit in the absolutely summable series
gives precisely the mass of the infinite intervals.

If there is an escape, its ordinary path contains a site $w$
prime to three. Indeed an odd departure must occur and its
output is a unit. By the relaxed reachability theorem
some path from one reaches $w$. Cut away everything through
its last return to one. Continuing ordinarily from $w$ gives
an infinite interval with strictly positive weight. Conversely
every such interval supplies an escape. The upper bound and
the implication from universal visits to zero use no
reachability input.

## The graph away from one

Work on positive integers greater than one and prime to three.
Keep the relaxed steps with both ends in this set. This graph
is strongly connected. From four we can reach any of its
vertices by cutting a path from one just after its last
departure from one. Conversely every vertex has a path to one.
Before the first hit it must pass four, unless it starts at two,
since the last two steps into one have to be $4,2,1$. From
two take
$$
              2,7,22,11,34,17,52,26,13,40,20,10,5,16,8,4 .
$$
These arguments use only relaxed reachability. Closed walks
through four have lengths of greatest common divisor one.
Indeed the following walks have lengths eight and thirteen
and meet at thirteen.
$$
 \begin{aligned}
     &4,13,40,20,10,5,16,8,4,\\
     &13,40,20,61,184,92,277,832,416,208,104,52,26,13 .
 \end{aligned}
$$
The second walk can be inserted into the first.

An extra ordinary cycle lies entirely in this graph. Take an
even site $v$ on the cycle. Reach it from four. At $v$ the
ordinary lap starts with $D$ and has weight one. A second
loop takes $U$ first and then returns by strong connectivity.
Its weight is positive.

Take powers to give the two loops the same length. If the
powered second loop has weight $w>0$, concatenating $k$
independent choices multiplies the sum of weights by
$(1+w)^k$. Fill the remainder ordinarily on the cycle.
This works at every sufficiently large length and proves
the exponential lower bound.

## If there is another cycle, there is one leading term

In this case there are $r>1$, $c>0$, and $1<r_0<r$ with
$$
                     S_n=c r^n+O(r_0^n).                       \tag{3}
$$
The same argument works for any positive bounded weights on the
changes tending to zero at infinity.

Let $r_*>1$ be the per-step lower growth bound supplied by
the two loops, and choose $1<\alpha<r_*$. Take a finite set
$B$ containing four and the even base of the loops, so large
that outside $B$ every row sum of outgoing weights is at most
$\alpha$. For $u,v\in B$ let $H_{uv}(z)$ sum the weights
times $z^{\text{length}}$ of all nonempty walks from $u$
to $v$ with no intermediate visit to $B$. Let $G_u(z)$ sum
the same monomials over walks starting at $u$ with no visit
to $B$ after the start, including the empty walk. Both
series are analytic for $|z|<1/\alpha$, since the total
weight in length $j\ge1$ is at most $C\alpha^{j-1}$. Split
at all visits to $B$. The initial step from one to four
gives
$$
           \sum_{n\ge0} S_n z^n
              =1+z[(I-H(z))^{-1}G(z)]_4.                      \tag{4}
$$

For $0<t<1/\alpha$ the matrix $H(t)$ is nonnegative and
irreducible by connectivity. Its Perron root increases
strictly from zero. Indeed $H(t')\ge(t'/t)H(t)$ if $t'>t$.
The root reaches one at a unique $R\le1/r_*$, since otherwise
the nonnegative expansion in (4) would converge for positive
$t>1/r_*$ close enough to $1/r_*$. At $R$ the eigenvalue
one is simple. For positive left and right eigenvectors
$l,h$ the derivative of the root is
$l^T H'(R)h/(l^Th)>0$. Equivalently the polar part of
$(I-H(z))^{-1}$ is
$$
                     \frac{h l^T}{(R-z)l^TH'(R)h}.
$$
This follows by splitting off the one-dimensional eigenspace
and expanding the inverse on its complement. It gives a
strictly positive coefficient of $1/(1-z/R)$ in (4).

For $|z|<R$ the series converges absolutely. On $|z|=R$,
if $H(z)b=b$ for a nonzero vector $b$, then
$|b|\le H(R)|b|$. Pair with $l$ to get equality, so $|b|$
is positive. Equality in the triangle inequality forces
the phase on each nonzero term of $H_{uv}(z)b_v$ to equal
the phase of $b_u$. Around any closed walk of total length
$j$ through the base this yields $(z/R)^j=1$. Such lengths
have greatest common divisor one, so $z=R$. Zeros of the
analytic determinant are isolated. After subtracting the
polar term the right side of (4) is analytic on a larger
disk. Cauchy's estimate gives (3) with $r=1/R$.

Thus $S_{n+1}/S_n\to r>1$ in the last case of (1). More
generally the excess of the growth rate over one is
detectable in a finite subgraph. Indeed any root strictly
between one and $r$ is beaten by retaining sufficiently many
terms in $H$ at a point between $R$ and the smaller of
its reciprocal and $1/\alpha$. Those finitely many walks
occur on a finite set of sites. Conversely every
finite growth rate on this graph is at most $r$ by access
from four.

## Scope

This is a research argument. An independent reading checked
the interval decomposition and the leading term. Its use of
relaxed reachability suffices to start from one and to connect
the graph away from one. There is no need to control either
the number or the heights of changes in those connecting
paths. Proving $\liminf_n S_n=0$ for even one such weight
law would settle the ordinary conjecture. The variation
bound alone permits a positive limit.
