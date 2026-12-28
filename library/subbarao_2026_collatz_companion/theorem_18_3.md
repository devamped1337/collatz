---
name: subbarao_2026_collatz_companion/theorem_18_3
title: "Theorem 18.3, a delay at the least unresolved unit"
desc: |
  For odd boxes of height 3^N, Subbarao obtains long delays
  before a smaller eligible orbit can reach the path of the
  least eligible start unresolved in the box.
tags: []
sources: []
created: 2026-12-28T02:50:29Z
updated: 2026-12-28T02:50:29Z
---

# Theorem 18.3, a delay at the least unresolved unit

[[subbarao_2026_collatz_companion/_index|Source digest]]

***

**Read status: claims checked.**

## Result

In Chapter 18 of *Ram Calculus and the Collatz Problem*,
Muralidhara Subbarao works with $Sx$, the odd part of $3x+1$,
and $U=\{x>0:\gcd(x,6)=1\}$. At $a>1$ in $U$ put
$\kappa(a)=\nu_2(a+1)$. Write $W(a)$ for the least $h\ge0$
such that some $x<a$ in $U$ visits $S^{\kappa(a)+h}a$ at
any odd index, allowing infinity. For $N\ge3$ let $A_N$ be
the least unit that fails to reach one with every odd site
at most $3^N$ through arrival.

On p. 100 he shows that for every integer $h\ge0$, arbitrarily
large $N$ satisfy $\kappa(A_N)+h\le N$ and no smaller unit
visits $S^jA_N$ at any $0\le j\le N+h$. Also
$\liminf_N A_N/2^N=0$. For every integer $l\ge0$ some
$a\in U$, $1<a<2^{2^{l+7}}-1$, satisfies $W(a)>l$.

## Check

Put $\rho=3/2$. For $f\ge0$ there is an even $2\le q\le2^{f+1}$
with $2^{f+3}\mid15\cdot3^q+1$. The powers of nine fill
the units congruent to one modulo eight by
$\nu_2(9^k-1)=3+\nu_2(k)$. From $x=15\cdot2^q-1$,
$q-1$ rises and a gap of two give $2(S^q x+1)=15\cdot3^q+1$.
There are at least $f$ further rises, multiplying the
translated height by $\rho^f$.

Take $f=3D$, $N=q+D$, $D\ge h+4$. The odd path leaves
the box, so $A_N+1\le15\cdot2^{N-D}$. This gives the
bound on $\kappa$ and keeps every odd site through $N+h$
inside, since $Sv+1\le\rho(v+1)$. A meeting before exit
would complete the path to one inside the box via a
smaller unit. This proves the assertion about $N$.

For the input bound take $f=l+5$ and the ceiling
$S^{q+f}x-1$. Its least unresolved unit $a$ satisfies
$a+1\le15\cdot2^q$. With $J=q+l+3$ the growth bound
keeps $a$ inside through $J$, since
$\rho^{l+5}/2>\rho^{l+3}$ and the heights are integers.
Now $\kappa(a)+l\le J$ and $q+4<2^{l+7}$.

[[../wiki/theory/g2_divergence/L16219_contact_at_the_least_unresolved_unit/_index|L16219]]
uses Subbarao's progression and obtains a distributional
bound by varying the odd multiplier. His proof with $D=h+4$
already gives a progression of density $2^{-3h-13}$ for
each fixed delay. The entropy bound in
[[../wiki/theory/g2_divergence/L16222_entropy_of_the_odd_multiplier/_index|L16222]]
gives a larger fraction on longer intervals. The same unit
could realize infinitely many of the delays.
