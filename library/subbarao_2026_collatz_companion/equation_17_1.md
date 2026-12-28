---
name: subbarao_2026_collatz_companion/equation_17_1
title: "Equation (17.1), the largest unresolved class"
desc: |
  Subbarao compares two maxima of entrance weights with
  the least odd unit that fails to reach one inside the box.
tags: []
sources: []
created: 2026-12-28T02:50:29Z
updated: 2026-12-28T02:50:29Z
---

# Equation (17.1), the largest unresolved class

[[subbarao_2026_collatz_companion/_index|Source digest]]

***

**Read status: claims checked.**

## Statement

Subbarao, pp. 90–93. Use the
[[subbarao_2026_collatz_companion/theorem_16_2|odd interval, dates, and exit time of Chapter 16]].
Label each site by its last odd site before exit, or by
its cycle up to rotation if it never exits. Exclude the class
of one. Let $A_N$ be the least remaining odd unit, meaning
prime to three, and let $m_X^{(h)}$ be the largest remaining
class mass with only sites surviving through $h$ counted.
For $N\ge3$, $h=0$ or $K$, and every $P>0$,
$$
 \frac{c_0}{A_N}-O_P(T^{-P})\le m_X^{(h)}
    \le C A_N^{-\delta}+O_P(T^{-P}),\qquad
 \delta=1-H_2\left(\frac{127}{128\log_2 3}\right)
       =0.04630649\ldots .
$$
Here $H_2$ denotes binary entropy. The two maxima tend to
$\kappa$ times the largest natural density of a component
missing one, or zero if none exists. Theorem 17.3 on p. 93
gives the elementary equivalence of the Collatz conjecture
with unboundedness of $A_N$.

## Argument and scope

Each initial class weight differs from the sum of $w-c$
there by just one outgoing weight for an exit class and by
zero on a cycle. Lemma 17.1 compares all surviving class
weights to the signed sums in first norm. Lemma 17.2
estimates such sums by taking a difference of two visits to
a smaller interval. For the lower estimate Subbarao places
disjoint sets of first visitors in a band where the difference
is positive. For the upper estimate he groups starts by the
first minimum with tilt $1/128$ and sums the reciprocal tail
using an entropy bound. The upper bound at time zero is per
class. At time $K$ the argument bounds a union avoiding all
smaller units.

The separate argument in
[[../wiki/theory/models_computation/tao_power_rate/L16216_entrance_mass_of_an_unresolved_class/_index|L16216]]
removes the errors at time zero and changes the range of
survival dates. In particular the survival statement there
does not replace Subbarao's estimate at $K$ for all $N$.
