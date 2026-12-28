---
name: subbarao_2026_collatz_companion/section_11_4
title: "Section 11.4, relations at a displaced height"
desc: |
  Subbarao's selection rule discards pairs of a row and
  a root. A spacing argument bounds the cost of the
  discarded pairs even when some intermediate steps fail.
tags: []
sources: []
created: 2026-12-28T02:50:29Z
updated: 2026-12-28T02:50:29Z
---

# Section 11.4, relations at a displaced height

[[subbarao_2026_collatz_companion/_index|Source digest]]

***

**Read status: claims checked.**

## Selection

On p. 61 Muralidhara Subbarao takes $1\le m\le H$ and a
root $3\le r<64^m$ of the allowed steps $8h'=9h+b$,
$b\in\{0,1\}$. A root has no predecessor among these
positive heights. Write $\mathcal L_l$ for sites with $l$
further steps and $R(x)=\lfloor(9x+1)/8\rfloor$ on all
heights. For integers $j\ge1$, $H\le2^{32j}$, and $l=13j+2$ select a pair
if $m\ge42$ and there are integers as follows.

* Start at $r$ and take $0\le t\le3m$ allowed steps to $z$.
* Put $u=m+\lceil t/35\rceil$ and $s=2u-D\ge0$, $0\le D<2^j$.
* Require $y=R^s z\in\mathcal L_l$ and $dy+c=9^s q$
  for $1\le d\le2^{4j}$, $|c|\le2^{4j}$, $1\le q\le2^{7j}$.

He obtains at most $2^{29j+4}$ selected pairs. No admissibility
condition is imposed between $z$ and $y$.

## Check

Record $D,d,c,q$ and the allowed residue $y\bmod8^l$. Two
different values of $u$ with the same record imply
$8^l\mid q(81^{|u-u'|}-1)$. Since
$\nu_2(81^b-1)=4+\nu_2(b)$ for positive $b$, this forces
$16|u-u'|\ge2^{32j+6}$, whereas $u,u'\le2H$.
The common $u$ gives $s,y$. Strict increase of $R$ recovers
$z$ and the unique allowed ancestry gives $r,t,m$. There are
$2^l$ possible residues. Multiplication gives the stated bound.

[[../wiki/theory/models_computation/L16220_displaced_relations_on_two_block_paths/_index|L16220]]
uses fewer digits for odd $q$. It also shows how to dispense
with a count of these pairs when testing the longest chain.
