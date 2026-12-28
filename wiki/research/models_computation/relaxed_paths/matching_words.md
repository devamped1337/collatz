---
name: research/models_computation/relaxed_paths/matching_words
title: "What do the ordinary endpoint and step counts determine?"
desc: |
  A visitor to one has eventually polynomially many matching
  words. Other cycles and escape give exponential growth. A
  cutoff on the sites of changes distinguishes the latter cases.
tags: []
sources: []
created: 2026-12-27T00:01:38Z
updated: 2026-12-27T00:01:38Z
---

# What do the ordinary endpoint and step counts determine?

***

On the positive integers use the operations
$$
 U(z)=3z+\sigma,\qquad D(z)=z/2\ \ (z\text{ even}),\qquad \sigma\in\{1,-1\}.
$$
Read words from left to right. One ordinary step of $T_\sigma$
uses $D$ on an even input and $UD$ on an odd input. A change
uses $U$ at an even input. Both choices at evens are legal.
In particular a word can end in $U$.

Take the first $n$ ordinary steps from $x$, and let $J_n$
count the odd departures. A **match** is any legal word from
$x$ with exactly $J_n$ upward steps, $n$ halvings, and endpoint
$T_\sigma^n x$. Count all matches by $M_n$. Count by $H_n$ those
allowing changes only at inputs at least $n$, and by $L_n(K)$
those allowing them only at inputs at most a fixed $K$.

## What the three counts detect

Fix $x$ and $\sigma$. Say that counts $b_n$ grow exponentially
if $\liminf_n n^{-1}\log_2 b_n>0$. All counts here are at most
$2^{2n}$. The possible outcomes are as follows.

| Ordinary path | $M_n$ | $H_n$ | $L_n(K)$ |
| --- | --- | --- | --- |
| Visits one | eventually polynomial on each phase | eventually one | at most polynomial |
| Enters another cycle | exponential | eventually one | exponential for some $K$ |
| Escapes | exponential | exponential | eventually constant for each $K$ |

The phases are the residue classes modulo $r=\log_2(3+\sigma)$.
Escape means tending to infinity. These cases exhaust the
possibilities, since repeating a site forces periodicity and a
path without repeats leaves every finite set. For $\sigma=-1$
the ordinary cycle $5,7,10$ gives an example of the second row.
For $\sigma=1$ the standard conjecture is exactly the assertion
that the lower rate of $M_n$ vanishes at every positive start.

The [[research/models_computation/relaxed_paths/word_substitutions|local identities]]
and the [[research/models_computation/relaxed_paths/interval_visits|bound on visits to an interval]]
used below need no reachability theorem or finite cover.

## Two products

For any word from $x$ to $y$ with counts $a,d$ put
$Q=\sigma(ra-d)$. Multiply the ratios of successive sites,
taking each upward input $z$ with its multiplicity. This gives
$$
 \begin{aligned}
 P&=\frac{2^d y}{3^a x}=\prod_z(1+\sigma/(3z)),\\
 2^Q (x/y)^\sigma
   &=\prod_z\left(\frac{2^r z}{3z+\sigma}\right)^\sigma .
 \end{aligned}                                                   \tag{1}
$$
Both products are the same for all matches. In the second
product a factor is one precisely at $z=1$. At every $z\ge2$
it is at least $8/7$ for plus and $5/4$ for minus.

## After visiting one

Suppose the ordinary first visit uses $A$ upward steps and
$\tau$ halvings. Allow the empty first visit for $x=1$.
At $n=\tau+rm$ we have $y=1$, $a=A+m$, and
$Q=\sigma(rA-\tau)$, independent of $m$. By (1) the number
of upward steps away from one is bounded independently of $m$.

Erase every elementary loop $UD^r$ between successive visits
to one. Each remaining first return uses an upward step away
from one. Thus the number of upward steps left is bounded,
and $Q$ bounds the remaining halving count as well. This
leaves a finite list of reduced words. Every such word from
$x$ to one with the required $Q$, with $a'$ upward steps and
$k$ remaining returns, contributes
$$
                       \binom{A+m-a'+k}{k}
$$
for all sufficiently large $m$. Indeed insert $A+m-a'$ elementary
loops in the $k+1$ slots at one. The equality of $Q$ gives the
correct number of halvings. Erasure and insertion are inverse
operations. A fixed upper cutoff on changes simply restricts
the list. For plus, appending the compulsory last halving into
one gives $M_{\tau+2m+1}=M_{\tau+2m+2}$ and likewise for the
restricted count. This proves polynomial growth.

For plus, let $q_*$ be the minimum of $2a-d$ over relaxed first
visits. The minimum exists since (1) gives $2a-d\ge-\log_2 x$.
Every non-elementary first return has $2a-d\ge1$ by (1), and
the loop
$$
               1,4,13,40,20,10,5,16,8,4,2,1
$$
attains one. Consequently the degree of the polynomial for
$M_n$ is $2A-\tau-q_*$. This is also the degree formula for
$L_n(K)$ if $K\ge4$ and $q_*$ is minimized with that cutoff.

Below four only a change at two is possible. The resulting
detour back to two follows seven, eleven, seventeen, thirteen,
and five as its odd sites. It adds six upward steps and ten
halvings. Since it strictly increases $Q$, there can be no
such detour in a match.

For minus, minimize $d-a$ over the allowed first visits to
obtain $q_*$. Now the degree is
$$
                   \left\lfloor\frac{\tau-A-q_*}{3}\right\rfloor
$$
without a cutoff or with $K\ge10$. Below ten it is zero.
Indeed any nonelementary return must start $1,2,5,14$. The
sets of possible outputs of the fourth, fifth, and sixth
upward steps are respectively
$$
 \{41,20\},\qquad \{122,59,29,14\},\qquad
 \{365,182,176,86,41,20\},
$$
by halving any number of times before the next upward step.
None is a power of two. Thus at least seven upward steps
are needed. Through the sixth the second product in (1)
is at least $(5/4)(7/5)(4/3)^3>4$, so $d-a\ge3$ and $d\ge10$.
The return
$$
       1,2,5,14,7,20,10,29,86,43,128,64,32,16,8,4,2,1
$$
attains three. Its changes are at two and ten. Insertions
of the ordinary lap $5,14,7,20,10,5$ can add any nonnegative
integer to this cost. For positive proposed degree, take a
minimizing first visit, use that many nonelementary returns,
and spend the remainder on one of them. If the degree is zero
the ordinary first visit suffices. At cutoff below ten a
return cannot leave the cycle entered at five. This proves
the formula, since the degree counts the largest possible
number of remaining returns.

## On missing one

Take $m$ through the last even departure in the first $n$
steps, or zero if there is none. Every odd shortcut multiplies
$z+\sigma$ by $3/2$. Thus $2^{n-m}$ divides the nonzero
integer $T_\sigma^m x+\sigma$. By (1) on this prefix,
$$
                 2^n\le 2x3^{J_m}P_m,                           \tag{2}
$$
where $P_m$ is its first product. For minus $P_m\le1$.
For plus every odd input on a miss is at least seven, since
one, three, and five visit one. Thus $3^{J_m}P_m\le(22/7)^{J_m}$.
In either case $2J_m-m$ is bounded below by a positive multiple
of $n$ up to a constant depending on $x$.

By the [[research/models_computation/relaxed_paths/word_substitutions|substitution bound]]
this proves exponential growth. On an eventual cycle all
ordinary sites and runs of consecutive odd steps are bounded.
The substitutions have bounded length there, so some fixed
$K$ suffices. On either periodic outcome the first change
would be on the bounded ordinary path, including the even
sites immediately after odd steps. Thus $H_n=1$ eventually.

On escape put $p=\log_3 2$ and let $h$ be its binary entropy.
By the [[research/models_computation/relaxed_paths/interval_visits|visit count]],
the number $W(X)$ of ordinary departures at most $X$ is
$O(X^h/(\ln X)^{3/2})$ for $X\ge2$. Summing reciprocals over
octaves bounds $|\ln P_m|$ uniformly. Equation (2) therefore
gives $J_m\ge pn-O_x(1)$. In the substitution bound requiring
all changes at inputs at least $Y$ loses $O(W(2^{15}\max(Y,9)))$
in the binary logarithm. This is $o(n)$ whenever
$$
                     Y=o((n(\ln n)^{3/2})^{1/h}).
$$
In particular take $Y=n^{1/h}$. The total reciprocal cost
$\sum 1/z$ over changes in each resulting word is at most
$n^{1-1/h}$, tending to zero. The lower binary rate is at
least $(2p-1)/6$ even with this stronger cutoff.

Finally fix an upper cutoff $K$ on escape. The bound on
$|\ln P_m|$ holds at every date. All contributions have the
same sign in the logarithm. A change at a bounded input
therefore consumes at least a fixed positive amount. The number
of changes is bounded. Between successive changes the path is
ordinary, starting at $x$ or at one of finitely many outputs
of a change. From each such start there are only finitely many
possible waits until a change at a site at most $K$. Infinitely
many visits to that finite set would entail a cycle, and the
absolute log contribution of a lap is strictly positive.

There are thus finitely many possible prefixes ending with
the last change, each with at most one ordinary completion
of the given length. The count $L_n(K)$ is bounded. It cannot
decrease, since appending the next ordinary step preserves
a match. This proves eventual constancy.

## Scope

This is a research argument. The positive classification and
its extension to both signs have had independent readings. The
proof distinguishes the possible outcomes at a fixed start.
It does not show that all positive starts for the plus sign
have zero lower rate.
