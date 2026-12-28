---
name: subbarao_2026_collatz_companion/section_22_3
title: "Sections 22.1–22.3, isolation on the fifth rise"
desc: |
  First contact occurs on the fifth rise. Among visitors
  coprime to six, a time cutoff or an odd peak cutoff suffices
  for uniqueness of the competing start.
tags: []
sources: []
created: 2026-12-28T02:50:29Z
updated: 2026-12-28T02:50:29Z
---

# Sections 22.1–22.3, isolation on the fifth rise

[[subbarao_2026_collatz_companion/_index|Source digest]]

***

**Read status: claims checked.**

## Statement

Subbarao, pp. 113–115, row F. Use the
[[subbarao_2026_collatz_companion/section_21_1|third-rise definitions]]
with $a=641257172839$, now $p=S^4u$, $q=Sp$. The same opening
and run of nine rises apply. No positive $x<a$ coprime to six
visits $p,t,h$. The start $X=584444299775$ has $S^{39}X=q$
and maximum odd site $M=1662138592001837$ at step 35.
If $S^jx=q$ with $x$ as above and
$$
             j\le60\quad\text{or}\quad
             \max_{0\le i\le j}S^ix<100M,
$$
then $(x,j)=(X,39)$.

## Check and scope

The original exclusion at $p$ has no deadline and uses a
compiler-evaluated test. For isolation at $q$ the author runs
a time test and a peak test. Each includes a second search
from the parents of $X$, for a total of four trees. The four final
exponents on the displayed path are $3,2,4,5$. Extending the
claim to starts divisible by three fails, since
$S(389629533183)=X$. The
[[../wiki/theory/g2_divergence/L16211_meetings_on_specified_rises/_proof|full count]]
removes both isolation cutoffs for the original domain.
