---
name: research/g0_cycles/odd_prime_support/squarefree_parts
title: Primes in the squarefree parts of odd cycle sites
desc: |
  The primes occurring to odd exponent at some odd site of a
  nontrivial positive cycle generate all units modulo 24. A return
  modulo 25 rules out the last proper subgroup.
tags: []
sources: []
created: 2026-12-24T04:33:47Z
updated: 2026-12-24T04:33:47Z
---

# Primes in the squarefree parts of odd cycle sites

[[research/g0_cycles/odd_prime_support/_index|..]]

***

Let $T(x)=x/2$ for even $x$ and $(3x+1)/2$ for odd $x$ on the
positive integers. Write $y_0,\ldots,y_{K-1}$ for the odd sites in
cyclic order on a cycle other than $\{1,2\}$. Put
$$
 P=\{p\text{ prime}\mid v_p(y_i)\text{ is odd for some }i\}.
$$
**The residues of the primes in $P$ generate the entire group of
units modulo $24$.**

## The restriction on the odd sites

Write $3y_i+1=2^{a_i}y_{i+1}$ with indices modulo $K$ and put
$n=\sum_i a_i$. Each incoming equation excludes divisibility by
three. Also $y_i\ge3$ since one belongs to the ordinary cycle.
Multiplying the equations gives
$$
 2^n=\prod_i(3+1/y_i)\le (10/3)^K,\qquad
 \frac nK<\frac74
$$
since $10^4<2^7\cdot3^4$. In particular some $a_i=1$.

Every unit square is one modulo $24$. Thus the subgroup generated
by $P$ contains every $y_i$ modulo $24$. If it is proper it lies in
a subgroup $H$ of order four, since the unit group is a vector
space of dimension three over $\mathbb F_2$.

The [[theory/g0_cycles/unit_support/L14485_twenty_odd_primes/_proof|six subgroup exclusions in L14485, Residue restrictions]]
use only membership of the odd sites in $H$ and the bound $n<2K$.
Here is the argument at the level of the sites. A step with $a_i=1$
starts at $3$ modulo four. Sources $7,23$ modulo $24$ then lead to
$11$ or $23$, and sources $11,19$ lead to $5$ or $17$, by reducing
$3y_i+1$ modulo $24$ before dividing by two. Every target is
$(-1)^{a_i}$ modulo three. Sources $1,17$ take exactly two halvings
and sources $5,13$ take at least three, by reduction modulo eight.

* In $\{1,5,13,17\}$ there is no source of a single halving.
  In $\{1,7,13,19\}$ there is no target for one.
* In $\{1,7,17,23\}$ any single halving leads to $23$, which
  then repeats with strictly increasing values.
* In $\{1,11,13,23\}$ the residue $11$ has no allowed successor.
  Removing it leaves only $23$ for a single halving, again forcing
  strict growth forever.
* In $\{1,5,19,23\}$ the same growth excludes $23$. Each single
  halving goes from $19$ to $5$ and is followed by at least three
  halvings. Pairing these steps gives $n\ge2K$.
* In $\{1,5,7,11\}$ assign weights $f(1)=f(7)=2$, $f(11)=1$
  and $f(5)=0$. Every step from $x$ to $z$ has
  $a_i\ge2+f(z)-f(x)$. Indeed the single halvings are
  $7\to11$ and $11\to5$. A step from $5$ to $1$ or $7$ takes
  at least four halvings since its exponent is even. Summing
  cancels the weights and gives $n\ge2K$.

This leaves $H=\{1,11,17,19\}$. Sources $11,19$ take one halving
and lead to $17$. Sources $1,17$ take two and lead to $1$ or $19$.
Thus only single and double halvings occur, and two singles cannot
be consecutive. Write $S(x)=(3x+1)/2$ and $D(x)=(3x+1)/4$ for
these two steps. Since $5\notin H$, every $v_5(y_i)$ is even.

## A multiple of five is necessary

Suppose no site is divisible by five. A site congruent to three
modulo five would lead to zero, so the possible transitions modulo
five are given by the table.

| $x$ | $S(x)$ | $D(x)$ |
| --- | --- | --- |
| $1$ | $2$ | $1$ |
| $2$ | $1$ | $3$ |
| $4$ | $4$ | $2$ |

A visit to $4$ forces a single from $4$ at every preceding step.
With $4$ excluded, a visit to $2$ requires both an incoming and an
outgoing single. Both possibilities violate the ban on consecutive
singles. This leaves only doubles at $1$, contrary to $n<2K$.

## Returns modulo 25

Every multiple of five on the cycle is zero modulo $25$ since its
valuation is even. Every site congruent to three
modulo five must be $8$ modulo $25$, since its successor is a
multiple of five and hence $3y_i+1\equiv0\pmod{25}$.

Work modulo $25$, where $S(x)=13(3x+1)$ and $D(x)=19(3x+1)$.
A return to zero cannot pass through $16$. Indeed the doubles from
$16$ follow
$$
 16\to6\to11\to21\to16.
$$
A single from these four residues must be followed by a double.
The four values of $D(S(x))$ in the displayed order are
$3,23,13,18$, all forbidden by the restriction on sites congruent
to three modulo five.

From zero the single leads to the forbidden $13$, so the first
step is a double to $19$. A single from $19$ leads to $4$ and
forces a double to $22$. Here a double leads to the forbidden
$23$ and a single leads to $21$ with a forced double to $16$.
Thus the step from $19$ must be a double to $2$. A single from
$2$ leads to $16$, so a third double leads to $8$. Both steps
from $8$ return to zero.

Consequently consecutive visits to zero are four steps apart,
with at least seven halvings in each interval. These intervals
partition the cycle, giving $n/K\ge7/4$, a contradiction. This
excludes the last proper subgroup.

## Lifting the modulus

The same primes generate the units $G$ modulo $3\cdot2^r$ for
every $r\ge3$. The kernel of reduction modulo $24$ is $G^2$.
Indeed every kernel element is one modulo three and one modulo
eight. Its square root modulo eight lifts from $2^j$ to $2^{j+1}$
for $j\ge3$ by choosing between an odd root $u$ and $u+2^{j-1}$,
whose squares differ by $2^j$ modulo $2^{j+1}$. Combine the root
with one modulo three by the Chinese remainder theorem. The reverse
inclusion follows since unit squares are one modulo $24$.

If $B$ is the subgroup generated by $P$ in $G$, generation modulo
$24$ now gives $G=BG^2$. Squaring is therefore surjective on the
finite abelian $2$-group $G/B$. Iterating squaring sends every
element to the identity, so this quotient is trivial.
