---
name: subbarao_2026_collatz_companion/section_21_1
title: "Section 21.1, contacts on the third rise"
desc: |
  Two examples have their first meeting with a smaller
  start coprime to six on the third rise, with two different
  choices of last parent.
tags: []
sources: []
created: 2026-12-28T02:50:29Z
updated: 2026-12-28T02:50:29Z
---

# Section 21.1, contacts on the third rise

[[subbarao_2026_collatz_companion/_index|Source digest]]

***

**Read status: claims checked.**

## Statement

Subbarao, Chapter 21, pp. 110–112, especially (21.1) and
Section 21.5. Let $S$ send an odd $a>0$ to the odd part of
$3a+1$. Start with exponents $1,1,2$, nine ones, and seven.
Put $u=S^3a$, $y=S^9u$, $p=S^2u$, $q=Sp$, $c=(u-1)/2$,
$t=(y-21)/64$, and $h=2u-1$. A visitor is a start $x<a$
coprime to six reaching the target at any odd step.

In both rows $3$ divides $c$, and $u,Sc,(y-1)/4,Sy$ are at
least $a$. There are no visitors at $p,t,h$. The following
starts reach $q$ in the least possible number $j$ of odd
steps with the least possible maximum $P$ of the odd sites.

| $a$ | $x$ | $j$ | $P$ |
|---:|---:|---:|---:|
| 231872130919 | 213765551263 | 78 | 832857766091045 |
| 267781664615 | 214019855599 | 51 | 231363358228325 |

The two last parents are $16p+5$ and $64p+21$ respectively.
In the second row dropping the restriction modulo three
would permit an immediate visit at $a$ from $178521109743$.

## Check and scope

A visit at an earlier reference date would continue to $p$.
The two other exclusions concern separate sites. Subbarao proves that each visitor must pass through the
displayed competitor in I. In II he obtains the lower bounds
by reverse exclusions. The
[[../wiki/theory/g2_divergence/L16211_meetings_on_specified_rises/_proof|independent count]]
checks the examples and counts the entire visitor sets.
Firstness here orders the visits of the reference trajectory.
The competition uses a different clock.
