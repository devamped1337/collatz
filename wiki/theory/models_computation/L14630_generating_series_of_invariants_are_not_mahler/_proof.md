---
name: theory/models_computation/L14630_generating_series_of_invariants_are_not_mahler/_proof
desc: |
  An inhomogeneous equation gives a homogeneous one, and a finite set
  of coefficients then gives a finite kernel by the theorem of
  Adamczewski, Bell and Smertnig. L14628 and L14629 make the function
  constant. The equivalence compares an invariant set with the empty
  set.
tags: []
sources: []
created: 2026-12-24T09:54:55Z
updated: 2026-12-26T01:44:11Z
---

# theory/models_computation/L14630_generating_series_of_invariants_are_not_mahler/_proof

***

This proves
[[theory/models_computation/L14630_generating_series_of_invariants_are_not_mahler/_index|L14630]]
from
[[theory/models_computation/L14628_odd_base_automatic_invariants_are_constant/_index|L14628]],
[[theory/models_computation/L14629_binary_automatic_invariants_are_constant/_index|L14629]]
and the two published theorems named in the statement. Equation (1)
is the one on the card.

## 1. Two reductions for Mahler equations

**Homogeneous equations.** Let $G\in K[\![z]\!]$ satisfy (1) in base
$b$. It also satisfies an equation of the same form with
$Q=0$ and with the $P_i$ not all zero. If $Q=0$ there is nothing to
do. Let $Q\ne0$, and put $E(z)=\sum_{i=0}^dP_i(z)G(z^{b^i})$, so that
$E(z)=-Q(z)$ and $E(z^b)=-Q(z^b)$. Then
$$
 Q(z^b)E(z)-Q(z)E(z^b)=0.                                          \tag{2}
$$
With $P_{-1}=P_{d+1}=0$ the coefficient of $G(z^{b^i})$ in (2) is
$$
 Q(z^b)P_i(z)-Q(z)P_{i-1}(z^b)\qquad(0\le i\le d+1).               \tag{3}
$$
Some $P_i$ is not zero, since otherwise (1) would give $Q=0$. Let
$j$ be the largest index with $P_j\ne0$. The coefficient (3) at
$i=j+1$ is $-Q(z)P_j(z^b)\ne0$. So (2) is the required equation. It
is a Mahler equation as defined by Adamczewski, Bell and Smertnig
(p. 2532), where the polynomials need only be not all zero.

**Powers of the base.** An equation (1) in base $b^m$ contains the
series $G(z^{b^{mi}})$. It is an equation in base $b$ with zero
coefficients at the other exponents. So a $b^m$-Mahler series is
$b$-Mahler.

## 2. Clauses (a) and (b)

Let $b$ be $p$ in (a) and $2$ in (b), and suppose that $F$ is
$b^m$-Mahler for some $m\ge1$. By Section 1, $F$ satisfies a
homogeneous equation in base $b$ over $K$. Its coefficients are the
values of $f$, and there are finitely many. By Theorem 11.1 of
Adamczewski, Bell and Smertnig the sequence $f$ is $b$-automatic. In
that paper, as here, this means that the $b$-kernel is finite.

In (a), L14628(b) says that $f$ is constant on the positive
integers. In (b), $p$ is prime with $2^{p-1}\not\equiv1\pmod{p^2}$,
so L14629(c) gives the same conclusion. Both contradict the
hypothesis that $f$ is not constant there.

## 3. Clause (c)

Let $p=3$, $c=1$. A set $U$ of positive integers is called
*invariant* if $n\in U$ and $T(n)\in U$ are equivalent for every
$n\ge1$. Let $U$ be invariant with $1\notin U$, let $f(n)=1$ for
$n\in U$ and $f(n)=0$ for all other $n\ge0$, and let
$F_U(z)=\sum_{n\in U}z^n$. Then $f(T(n))=f(n)$ for $n\ge1$. For
$b=2$ and for $b=3$ the following holds:
$$
 F_U\text{ is }b\text{-Mahler}\iff U=\varnothing.                  \tag{4}
$$
If $U$ is empty, $F_U=0$ satisfies (1) with $d=0$, $Q=0$,
$P_0=1$. If $U$ is not empty, $f$ takes the value $1$ on $U$ and
the value $0$ at $1$, so it is not constant on the positive
integers. By (a) and (b) with $m=1$ and $p=3$, where
$2^2\not\equiv1\pmod9$, the series $F_U$ is not $b$-Mahler.

Now let $U$ be the set of $n\ge1$ whose orbit does not contain
$1$. It misses $1$. It is invariant: if the orbit of $T(n)$
contains $1$, so does the orbit of $n$. Conversely let
$T^i(n)=1$. If $i\ge1$, the orbit of $T(n)$ contains $1$. If
$i=0$, then $n=1$ and $T(n)=2$, whose orbit contains $1$. Here
$F_U=B$, and $U=\varnothing$ says that every positive integer
reaches $1$. This proves (c).

The set of starts that enter a cycle other than $\{1,2\}$ and the set
of starts with an unbounded orbit are invariant and miss $1$ as well.
Whether an orbit enters a given cycle, and whether it is unbounded,
does not change when its first term is dropped. So (4) applies to them.

## 4. Clause (d)

Let $p=3$, $c=-1$. The map has the three cycles
$$
\begin{split}
 &1\to1,\qquad 5\to7\to10\to5,\\
 &17\to25\to37\to55\to82\to41\to61\to91\to136\to68\to34\to17 .
\end{split}
$$
They are pairwise disjoint. Fix one of the cycles and let $V$ be
the set of $n\ge1$ whose orbit enters it. This set contains the
chosen cycle and is disjoint from the other two, because an orbit
that has entered a cycle stays in it.
So the indicator of $V$, with value $0$ at $0$, takes both values on
the positive integers. It is constant along orbits as in Section 3.
Clauses (a) and (b) at $p=3$ give (d).
