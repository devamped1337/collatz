---
name: research/models_computation/relaxed_paths/weighted_matches
title: "Can the starting integer vary in the matching-word test?"
desc: |
  Maximize the weight of early changes over a growing finite set.
  The limit separates convergence to one, escape alone, and the
  existence of another cycle.
tags: []
sources: []
created: 2026-12-27T00:06:10Z
updated: 2026-12-27T00:06:10Z
---

# Can the starting integer vary in the matching-word test?

***

For $U(z)=3z+1$ and $D(z)=z/2$ write $T$ for the shortcut that
takes $D$ from an even input and $UD$ from an odd one. Let
$J_n(x)$ count the odd departures through $n$ shortcuts.
A [[research/models_computation/relaxed_paths/matching_words|match]]
takes $x$ to $y=T^n x$ in $J_n(x)$ upward steps and $n$
halvings. Each use of $U$ at an even input is a change.

## A finite maximum

Write $h$ for the binary entropy at $p=\log_3 2$. Fix
$\lambda>0$ and $s\ge h$. Give a match weight
$$
                        \prod_{z\text{ changed}}\lambda z^{-s},
$$
using the input of every change, including repetitions.
Write $Z_{n,r}(x)$ for the sum over nonordinary matches
whose first change has at least $r$ halvings still to come.
Take **any** integer sequences
$$
 K_n\to\infty,\qquad r_n\to\infty,\qquad n-r_n\to\infty .
$$
Use zero for an empty maximum. Then
$$
 \lim_{n\to\infty}
 \max_{\substack{1\le x\le K_n\\ T^nx\ge5}} Z_{n,r_n}(x)
 =
 \begin{cases}
  0 & \text{if all reach one},\\
  c_{\lambda,s}\in(0,\infty)&\text{if some escape and there is no other cycle},\\
  \infty&\text{if there is another cycle}.
 \end{cases}                                                     \tag{1}
$$
Require in addition that $x,Tx,\ldots,T^nx$ be distinct.
If $s\ge1$ or there are only finitely many cycles, the limit
under this restriction equals
$$
             c_{\lambda,s}=\sup_{x\text{ escaping}}\lim_{n\to\infty}
                           Z_{n,0}(x)                            \tag{2}
$$
with zero for an empty supremum. In particular at $s=1$,
$K_n=n$ and $r_n=\lfloor n/2\rfloor$ give two finite tests.
The exponent $h$ makes the proof elementary, with no finite
inputs on the behavior of small orbits. A range of weights
is described below.

## A uniform bound up to the first repeat

Take a qualifying ordinary path with distinct departures
$x,\ldots,T^{n-1}x$ and no earlier one. The
[[research/models_computation/relaxed_paths/interval_visits|visit estimate]]
implies
$$
  \sum_i v_i^{-h}\ll1,\qquad
  \sum_{v_i>K} v_i^{-h}\ll(\ln K)^{-1/2}\quad (K\ge2)
$$
on every such segment $v_i$, uniformly over its start and
length. Thus the product
$$
               P=\prod_z(1+1/(3z))=\frac{2^ny}{3^{J_n}x}
$$
over the upward inputs $z$ of the ordinary path is bounded by
an absolute constant. The equality holds on every match.
Consequently every match has at most $b_H=O(H)$ upward steps
at sites at most $H$, for any fixed $H\ge1$.

## Weights at or below the reciprocal

First let $s\ge1$ and put $w(e)=\lambda e^{-s}$. At each
visit to an even input $e$, choose the changed step independently with
probability $w(e)/(1+w(e))$. At an odd input take the
compulsory upward step. The probability of a particular
match is its weight divided by
$$
                      \prod_e(1+w(e)),
$$
over **all** its even departures. On any match we have
$$
  \sum_e 1/e\le 2\sum_z 1/z+1/y\le8\ln P+1/y ,
$$
where $z$ now runs over all its upward inputs. Indeed group
each upward step with the preceding consecutive halvings.
The halving inputs in such a group sum in reciprocals to
less than the reciprocal of its upward input. Count the
upward input itself if even, and bound the trailing halvings
by $1/y$. Finally $1/z\le4\ln(1+1/(3z))$. Hence the
denominator of the probability is at most $\exp(O(\lambda))$.
Distinct matches give disjoint events since their lengths
are equal. This bounds the sum of weights by a constant.
Even if further cycles exist, this argument needs only the
distinctness of the original departures.

The input of a possible first change is $v$ on a shortcut
from an even $v$ and $3v+1$ on one from an odd $v$. In both
cases it lies in $[v,4v]$. The probability of a first change
above $K$ is therefore $O_\lambda((\ln K)^{-1/2})$ by the
ordinary visit bound and the union bound. The same estimate
holds for its contribution to the weight sum.

## The entropy exponent

Now suppose there are finitely many cycles and $h\le s<1$.
Follow the ordinary path until a chosen change. After it
resume the ordinary rule until the next one. For each such
wait the sum of weights of possible next changes is bounded
by a constant $A_\lambda$, and the part above $K\ge4$ is
$O_\lambda((\ln K)^{-1/2})$. Indeed before reaching a cycle
we have the same visit bound. Every lap adds at least the
minimum of the finitely many positive log products of the
cycles. Thus the uniform bound on $P$ also bounds the number
of laps, and the possible cycle sites form a finite set. Only waits which can
still be completed to a match are counted.

Choose $H$ so large that the sum above $H$ in any wait is
at most $1/2$. At most $b_H$ changes are at or below $H$.
Between them the unrestricted number of consecutive changes
above $H$ costs at most $\sum_{k\ge0}2^{-k}=2$ in total
weight. Once the changes and waits are specified there is
at most one ordinary finish at the required counts. Thus
all matches together have weight at most
$$
                    2\sum_{j=0}^{b_H}(2A_\lambda)^j .
$$
The same bound applies to continuations after any given first
change, so the contribution with first change above $K$ is
again $O_\lambda((\ln K)^{-1/2})$.

## Passing to fixed starts

Consider the unrestricted maximum with no extra cycle,
or the distinct maximum when $s\ge1$ or the cycle list is
finite. Every ordinary path in either maximum has distinct departures and cannot have
visited one. Its endpoint would then be at most two.

In each maximum discard all words making their first change above
$K$. The discarded weight at any start is uniformly small by the
preceding arguments. If there is a word left, cut the common
ordinary prefix at the first shortcut departure $z\le K$.
No remaining word has yet changed. If the prefix uses $d$
halvings, the suffix is a match at $z$ for $n-d\ge r_n$
halvings. The distance of the first change from the end in
halvings is unchanged. The weights of these suffixes sum to
at most $Z_{n-d,0}(z)$.

For fixed $K$ and all large $n$, the only possible such $z$
are escaping starts. Indeed a visitor eventually has no
qualifying endpoint. In the distinct maximum any other
periodic outcome also becomes impossible. On escape $Z_{j,0}(z)$
is nondecreasing by appending ordinary steps, bounded as above,
and eventually positive by the
[[research/models_computation/relaxed_paths/word_substitutions|substitution bound]].
This gives the upper limit in (2) by letting $K$ grow.

Conversely every finite set of matches counted at one date
of one escaping start qualifies for all sufficiently large $n$
after appending ordinary steps. Here we use $K_n\to\infty$
and $n-r_n\to\infty$. This gives the lower limit, with zero
when there is no escape.

## An additional cycle

On a periodic miss of one the
[[research/models_computation/relaxed_paths/matching_words|matching-word count]]
supplies a nonordinary match on a whole number of laps. Fix
one such match, of weight $w>0$ and halving count $l$. From
the same fixed start use $\lfloor(n-r_n)/l\rfloor$ blocks,
each the original or the changed word. Finish ordinarily.
All endpoints qualify since the cycle avoids the first four
positive integers. The total nonordinary weight is at least
$$
                   (1+w)^{\lfloor(n-r_n)/l\rfloor}-1 .
$$
This proves the last case of (1) for every $s\ge h$.

## Grouping matches by their first change

There is a version of the distinct maximum valid for every
$s\ge h$, even with infinitely many cycles. At the ordinary
opportunity $e_i$ after $i$ halvings, group the matches
making their first change there. Let $R_i$ sum the products
of all weights **after** that change over this group. For a
fixed $B>0$ replace $Z_{n,r}$ on both sides of the test by
$$
                  \sum_{0\le i<n,\ n-i\ge r}
                          \lambda e_i^{-s}\min(B,R_i).
$$
In this formula we count opportunities before the $n$th
halving. A first change cannot occur later since the ordinary
path has already used all its upward steps.

The distinct maximum still has limit (2) with this replacement.
The tail above $K$ costs at most $B$ times the sum of possible
first weights there. That tends uniformly to zero by the visit
estimate. Cutting the ordinary prefix retains each remaining
group in full, and ordinary continuation preserves its weight
before capping. This proves the claim by the same limits.
Without the distinctness requirement an extra cycle still
forces divergence. Insert a single changed block at each
possible position in turn. Each first change contributes at
least the smaller of $w$ and $B$ times its first weight, and
the positions are distinct.

## Scope

This is a research argument. The maximum uses finite lists
at each $n$. The proof takes limits without giving a rate at
which a bounded set of starts must visit one or repeat. A
positive lower limit would disprove the ordinary conjecture.
