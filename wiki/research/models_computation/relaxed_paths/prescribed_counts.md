---
name: research/models_computation/relaxed_paths/prescribed_counts
title: "How many changes do prescribed counts require?"
desc: |
  A positive proportion of inputs admit paths at the prescribed
  counts. With exponentially few exceptions, even an arbitrary
  endpoint requires more than one change per 214 halvings.
tags: []
sources: []
created: 2026-12-26T23:09:52Z
updated: 2026-12-26T23:09:52Z
---

# How many changes do prescribed counts require?

***

Use $U(z)=3z+1$ at any positive integer and $D(z)=z/2$ only
at even integers. A change means choosing $U$ on an even input.
Let $a$ tend to infinity through integers and take the unique
integer $b$ such that
$$
        \frac{133}{200}\le\frac{2^b}{3^a}<\frac{133}{100}.
$$
Write $p=3^a$, $q=2^b$. The following statements concern words
with exactly $a$ upward steps and $b$ halvings.

1. A positive proportion of $1\le x\le q$ admit such a word
   to a prescribed target $w=w_a(x)$ prime to three.
2. For some $\epsilon>0$, apart from $O(2^{(1-\epsilon)b})$
   starts in this whole interval, every such word makes
   more than $b/214$ changes. This holds for any target.

The second statement needs no reachability theorem. The
combination shows why the
[[research/models_computation/relaxed_paths/high_departures|height constraint]]
is different from a bound on the number of changes.

## A positive proportion of starts

The sixteen rows $x\equiv2\bmod 8$ of the
[[../library/astra_2026_relaxed_collatz_conjecture/proposition_1_2|prescribed-count criterion]]
each give the interval $[122/200,240/200]$. Take all integers
$$
     111p/100\le c\le170p/100,\qquad
     c\equiv-2p\pmod8,\qquad 3\nmid c .
$$
Solve $px+c\equiv0\bmod q$ for $1\le x\le q$. Then
$x\equiv2\bmod 8$ and $w=(px+c)/q$ is a positive integer
prime to three. The criterion applies since the displacement
is $c/p-1/2$. The interval for $c$ has length $59p/100<q$,
so these starts are distinct. Their number is
$59p/1200+O(1)$.

For $a\ge5$ no ordinary word gives this endpoint at these
counts. Indeed at least $i$ halvings must precede the $i$th
ordinary upward step from an even start. The formula for
the offset would imply
$$
       c/p\ge\sum_{i=1}^a(2/3)^i=2(1-(2/3)^a)>170/100 .
$$

## Counting words with few changes

Cut after each halving. In block $j$ let $u_j\in\{0,1\}$
denote the initial parity and $k_j$ the number of changes.
The number of upward steps in the block is $u_j+2k_j$.
Indeed each upward step switches parity and the last
departure in the block is even. A final run with $k_*$
changes has length at most $2k_*+1$. Thus at most $K$
changes require
$$
 \sum_{j=1}^b u_j\ge a-2K-1,\qquad
 \sum_{j=1}^b k_j\le K .
$$

For fixed $k_1,\ldots,k_b$, the vector of initial parities
is in bijection with the starting residues modulo $q$.
On initial parity $u$ write the block input as $2t+u$.
The output $D U^{u+2k_j}(2t+u)$ is affine in $t$ with
odd slope $3^{u+2k_j}$. It permutes residues modulo each
power of two. Induction on the remaining blocks proves
the bijection. Counting all weak compositions with a slack
variable bounds the number of possible starts by
$$
       {b+K\choose K}\sum_{j\ge a-2K-1}{b\choose j}.
$$
This bound counts a start again if another vector of changes
works for it.

Take $K=\lfloor tb\rfloor$, $\alpha=\log_3 2$, and let
$h(u)=-u\log_2 u-(1-u)\log_2(1-u)$. Since $a=\alpha b+O(1)$,
for $0<t<(\alpha-1/2)/2$ the upper exponent per halving in
base two is at most
$$
            (1+t)h(t/(1+t))+h(\alpha-2t)+o(1).
$$
This follows by bounding each binomial coefficient with
upper index $n$ and lower index $j$ by $2^{nh(j/n)}$
and using that $h$ decreases to the right of $1/2$.
Every $t$ with limiting bound below one works. For $t=1/214$
use $3^{41}<2^{65}$ to replace $\alpha$ by $41/65$ in this
upper bound. Exponentiating reduces the strict inequality
to the integer comparison
$$
 215^{215\cdot65}n^n<428^n m^m(n-m)^{n-m},\qquad
 n=65\cdot214,\qquad m=41\cdot214-130.
$$
This proves the asserted exponential saving.

## A consequence for slowly decreasing costs

Fix $\nu>0$. Charge $(1+\log_2 z)^{-\nu}$ for a change at $z$.
There are $\gg q$ starts $x\asymp q$ from the first statement
for which the least total charge to the indicated $w$ at the
given counts is
$$
                            \asymp_\nu b^{1-\nu}.
$$
Indeed discard a sufficiently small initial fraction of the
interval and the exceptional starts. The product of step ratios
is the same for all admissible words to that target. As in the
[[research/models_computation/relaxed_paths/high_departures|height argument]],
every upward input is above $2x/15$. Even without any halvings
no such input exceeds $3^a(x+1/2)$. Each charge is therefore
comparable to $b^{-\nu}$. There are more than $b/214$ and
at most $a$ of them. Neither lower bound applies when the
two counts can be chosen anew.

## Reading and scope

This is a research argument with no tier. One Astra reader
derived the counting bound. A second Astra reader derived the
price comparison. A further Astra reader checked the arguments
and the finite comparisons. The existence argument uses the source
criterion at its recorded partial verification status.
