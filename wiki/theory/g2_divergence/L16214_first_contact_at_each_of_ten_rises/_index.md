---
name: theory/g2_divergence/L16214_first_contact_at_each_of_ten_rises
desc: |
  On one binary progression a prescribed rise among ten can
  be the first contact with any smaller start. On rise four
  either of two last parents can be prescribed.
tags: []
sources: []
id: L16214
statement: |
  For S(a) the odd part of 3a+1, T the positive shortcut, and
  each k=1,...,10 there is a set of starts a coprime to 6 of
  positive natural density with exponents 1,1,2, ten ones and
  seven. Put u=S^3 a, y=S^10 u, p=S^(k-1) u, q=S p, t=(y-21)/64,
  h=2u-1. No positive start below a visits p,t,h, and an odd
  start below a coprime to 3 reaches q. First shared site q
  is at shortcut date k+4 and odd index k+3. At k=4 either
  of 16p+5,64p+21 can be required as last odd parent for
  a visitor on a set of positive density. [map: S, T]
status: proved
tier: 0
depends_on:
- L16210
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/g2_divergence/L16214_first_contact_at_each_of_ten_rises

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L16214_first_contact_at_each_of_ten_rises/_proof|_proof]]: Prescribe the last word and solve for the earlier rises
by one ternary congruence. Three inverse trees exclude
all contacts that would come too soon.

[[theory/g2_divergence/L16214_first_contact_at_each_of_ten_rises/evidence/_index|evidence/]]: Reconstruct the visitors and the bounds for the three
targets on all eleven progressions.

***

**First contact can be prescribed at any of ten consecutive
rises with the opening and closing exponents fixed.**

## Statement

Let $T$ be the shortcut, $S$ the map on positive odd integers
taking the odd part of $3a+1$, and $g(a)=\nu_2(3a+1)$.
Use the opening and side conditions of Muralidhara Subbarao's
[[../library/subbarao_2026_collatz_companion/section_21_1|Chapter 21]],
now allowing ten rises. Thus the exponents are
$$
                1,1,2,\ \underbrace{1,\ldots,1}_{10},\ 7.
$$
Write $u=S^3 a$, $y=S^{10}u$, $c=(u-1)/2$, $t=(y-21)/64$,
and $h=2u-1$. For each $1\le k\le10$, put $p=S^{k-1}u$,
$q=Sp$. There is a set of positive natural density of $a$
prime to six satisfying all of the following.

- $3\mid c$ and $a\le\min(u,Sc,(y-1)/4,Sy)$.
- No positive start below $a$ visits $p,t$, or $h$ under $T$.
- A smaller start prime to six reaches $q$ under $S$.
  In particular $q$ is the first site on the trajectory
  shared with any smaller start. Its shortcut date is $k+4$
  and its odd index counting from zero is $k+3$.

At $k=4$ the last odd parent used by the smaller start
can be prescribed as either $16p+5$ or $64p+21$. Each of
the eleven conclusions holds on more than one fifth of its
specified progression in the sense of natural density.

## What it does not give

There is no restriction on the time of any competitor.
The exhibited visitor need not be fastest or unique. No
assertion is made for arbitrarily many rises.

## What was on file and what is new

Subbarao exhibits distinct parent routes and long delays
in specific examples. The
[[theory/g2_divergence/L16211_meetings_on_specified_rises/_index|full visitor counts in L16211]]
retain the words of those examples. Here different starts
impose the same initial fourteen exponents for every choice
of the contact index. The exclusions include competitors
divisible by three.

## Standing

Proved, tier 0. The proof applies the long-arrival bound
from [[theory/g2_divergence/L16210_small_ancestors_under_ternary_lifts/_proof|L16210]].
The rest is a finite computation by integer comparisons.

## How to verify

The [[theory/g2_divergence/L16214_first_contact_at_each_of_ten_rises/evidence/_index|enumeration]]
includes all shorter words, with the omitted parts of the
three trees bounded by geometric series. Check the tie
comparison before removing leaves divisible by three.
An independent mathematical reader (GPT-6) checked the proof
and recomputed all 33 bounds by grouping leaves by exponent sum.

## Roadmap

The table gives separate progressions for different first
dates. Extending the construction uniformly would require
control of the side targets as the number of rises increases.
