---
name: theory/g0_cycles/L15818_matching_paths_with_a_choice_of_clock/_proof
desc: |
  Transport the endpoint differences in each direction.
  Interpolate the resulting bounds at two, three and
  infinity using the same clock across consecutive gaps.
tags: []
sources: []
created: 2026-12-27T00:43:37Z
updated: 2026-12-27T00:43:37Z
---

# theory/g0_cycles/L15818_matching_paths_with_a_choice_of_clock/_proof

***

We prove (1) of the [statement](_index.md) with the
omissions allowed there. A gap contributes through the
gain of a suffix. An affine addition inside a match is
common to both paths, so there is only one copy of
its cost.

## Coordinates and the two finite places

Index the marks $i=1,\ldots,k$ in forward order. Write
$a_i,b_i$ for their start and end cuts on $x$. Use
$x$ for the common scale at each pair of aligned cuts,
even when the clocks differ. Write $f=f_x$ and use
$$
                X=2^{-f}x,\qquad Y=2^{-f}y
$$
at the cuts, where the actual state of $y$ is at its own
cut. Along mark $i$ the difference $U_i=X-Y$ is constant
and nonzero. Indeed both coordinates receive the same
additive increments after normalization. Set $Z_i=Q U_i$.
The endpoint integrality gives
$$
 \log|Z_i|_2\le-h_x(b_i),\qquad
 \log|Z_i|_3\le\theta r_x(a_i).                               \tag{3}
$$
Use the terminal difference at two and the initial
difference at three. Each $Z_i$ has denominator
supported on two and three.

## A relative multiplier

We give one construction in either direction. Traverse
a piece from cut $b$ to cut $a$ in the chosen direction,
using the corresponding cuts on each path. Set
$$
 u=f_x(a)-f_x(b),\qquad v=f_y(a)-f_y(b),\qquad T=2^{v-u}.
$$
Use $A,B$ for $S$ on the piece on $x,y$ respectively
in forward traversal, and for $V$ in reverse traversal.
In particular $A\ge\max(0,u)$ and $B\ge\max(0,v)$.
We have
$$
 X_a=X_b+2^{-f(a)}e_x,\qquad
 Y_a=T Y_b+2^{-f(a)}e_y,\qquad
 |e_x|\ll n2^A,\quad |e_y|\ll n2^B.                         \tag{4}
$$
In the forward direction an additive term transported
to the end is $C/3^p$ times the multiplier from just
before its own step to the end. In reverse the additive
term of the reversed step is $-C/3^p$. This proves both
estimates by summation. On a mark $T=1$ and $e_x=e_y$.

Only gaps between marks need a multiplier $T$. Write
$D$ and $P$ for the increments on $y$ minus those on
$x$ in $h$ and $r$ respectively on the oriented gap.
Then $T=2^{-D}3^P$, $\log T=\theta P-D$ and the clock
condition is $(1-c)D+c\theta P=o(n)$. Thus
$$
 \log|T|_2=-c\log T+o(n),\qquad
 \log|T|_3=-(1-c)\log T+o(n).                               \tag{5}
$$
Whenever $T\ne1$ we have
$|1-T|\ge\max(1,T)2^{-o(n)}$. This is immediate
outside $[1/2,2]$. Inside it (5) gives $D,P=o(n)$,
so the denominator of the nonzero difference has
sublinear bit length. A fixed number of these losses
can be absorbed into the final error.

## Real rows in one traversal

At the entrance to each mark in this traversal construct
a row $R_i$ in the $U$ coordinates. It has coefficient one
on $U_i$ and otherwise uses only earlier marks in the
traversal. Its coefficients are rational functions of
the intervening multipliers from a fixed finite list.
We construct costs $F_i\ge0$ such that
$$
 \log|R_i|\le -f(a)+F_i+o(n),\qquad
 \sum_iF_i\le D_{\pm},                                       \tag{6}
$$
where $a$ is this entrance cut, $D_+$ is used forward
and $D_-$ in reverse. Allow $\log0=-\infty$ for values
of forms. All bounds will be added as assigned, without
division by values.

At the first entrance the two real states have size
at most $2^{H_x^\pm+A+o(n)}$ and $2^{H_y^\pm+B+o(n)}$
using the gap from the outer endpoint. Take $R_i=U_i$.
Charge the larger of these two exponents without its
error as $F_i$. Retain the smaller as $M'$. We have
$$
 X_a=L'+E',\qquad Y_a=L'-U_i+E',\qquad
 |E'|\le2^{-f(a)+M'+o(n)}.                                 \tag{7}
$$
Take $L'=0$ if retaining $X_a$ and $L'=U_i$ otherwise.
The cost and the retained exponent together use just
the two endpoint heights and the two outer gap costs.

Across the mark keep the linear form $L=L'$ and add
the common affine increment in (4) to the residual.
At its exit $b$ the representation is
$$
 X_b=L+E,\qquad Y_b=L-U_i+E,\qquad
 |E|\le 2^{-f(b)+M+o(n)},\qquad M=M'+A_{\rm mark}.
$$
Here $A_{\rm mark}$ is the suffix gain in this traversal.
It bounds the gain of the whole mark and is nonnegative.
This update is unnecessary after the last entrance.

Let $j$ be the next mark. In the intervening gap use
(4) and form
$$
 R_j=U_j-(1-T)L-TU_i
            =(1-T)E+2^{-f(a)}(e_x-e_y).
$$
Charge $F_j=\max(A,B)$ if $T=1$, and otherwise take
$F_j=\max(A,B,M+u,M+v)$. This gives the first part
of (6). In both cases we restore (7) with $j$ in place
of $i$, with $M'\ge0$ and
$$
                   F_j+M'\le M+A+B.                           \tag{8}
$$

- If $F_j=\max(A,B)$, take $L'=L$, $M'=M+A$ for $A\le B$.
  Otherwise take $L'=T(L-U_i)+U_j$ and $M'=M+B$.
  This retains the coordinate of smaller cost.
- In the remaining case $T\ne1$ and $F_j=M+\max(u,v)$.
  Take
  $$
   L'=L+R_j/(1-T),\qquad
   E'=2^{-f(a)}(e_y-T e_x)/(1-T),\qquad
   M'=\max(B+u,A+v)-\max(u,v).
  $$
  The relative lower bound after (5) gives (7).
  The inequalities $A\ge u$, $B\ge v$ and $A,B\ge0$
  give $M'\ge0$ and (8).

This proves (6) by summing. The coefficients have only
products of nonzero factors $1-T$ as denominators, with
bounded degrees because $k$ is bounded.

## Combining the traversals

The forward and reverse real rows have costs (6) at
$a_i$ and $b_i$ respectively. Formally adding (3) to each
real bound with $\log Q$ included gives
$$
 \begin{aligned}
  -h_x(b_i)+\theta r_x(a_i)-f(a_i)&=-h_x(I_i),\\
  -h_x(b_i)+\theta r_x(a_i)-f(b_i)&=-\theta r_x(I_i).
 \end{aligned}
$$
Here an increment on mark $i$ is denoted by $h_x(I_i)$
or $r_x(I_i)$. The weighted sum with weights $1-c,c$ thus
gives the desired inequality if a negative linear upper
bound for the sum is impossible. The coefficients of the
real rows depend on the paths. The [fixed forms
argument](fixed_forms.md) rules out that deficit using
the finite-place rational Subspace Theorem and (5).

## Forward data on positive integer paths

Use $Q=1$. Denote the sums of $(d-\theta p)^+$ by
$W_x,W_y,W_I$ in the notation for $P_x,P_y,P_I$.
Each $S$ is bounded by the corresponding sum of
positive gains, each $V$ by the sum of drops. We can
include all outer gaps and marks in these bounds.
For a path $z$ of bounded departure multiplicity,
$$
 H_z^- = H_z^+ +P_z-W_z+O(\log(n+2)).
$$
For an individual or grouped step from $w$, the log
correction is $\log(1+C/(3^p w))=O(1/w)$ by the bound
on $C/3^p$ and positivity of the shortcut additions.
There are $O(n)$ such steps. Bounded multiplicity even
just at their starts gives the harmonic estimate.
It follows that
$$
 \begin{aligned}
 D_+&\le H_x^++H_y^++P_x+P_y-P_I,\\
 D_-&\le H_x^++H_y^++P_x+P_y-W_I+O(\log(n+2)).
 \end{aligned}
$$
The left side of (1) equals $h(I)+c(P_I-W_I)$.
Inserting these bounds proves (2). At $c=0$ the first
bound alone suffices, with no multiplicity assumption.
