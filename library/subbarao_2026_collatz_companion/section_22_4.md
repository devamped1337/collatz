---
name: subbarao_2026_collatz_companion/section_22_4
title: "Section 22.4, two exclusions on the fourth rise"
desc: |
  An optimal fourth-rise visit has a unique fastest start and a
  second peak minimizer. The earlier-site and side-site tests
  cover all paths satisfying either of two bounds.
tags: []
sources: []
created: 2026-12-28T02:50:29Z
updated: 2026-12-28T02:50:29Z
---

# Section 22.4, two exclusions on the fourth rise

[[subbarao_2026_collatz_companion/_index|Source digest]]

***

**Read status: claims checked.**

## Statement

Subbarao, pp. 113 and 115, row D. The reference start is
$a=14128432524415$. From $u=S^8a$ there are eight successive
exponents one, followed by a seven. Set $y=S^8u$, $p=S^3u$,
$q=Sp$, $t=(y-21)/64$, and $h=2u-1$ in the notation of
[[subbarao_2026_collatz_companion/section_21_1|Section 21.1]].

Among starts below $a$ coprime to six, $11895998569631$
alone attains the least time 62 to $q$. It has maximum odd
site $292967176826292353$ at step 54. This is the minimum
peak, also attained by $10574220950783$ in 64 steps.
No such start visits $p,t,h$ in at most 62 steps or with
maximum odd site strictly below $10^6a$.

## Check and scope

The remaining question in Section 22.4 is whether any such
start reaches one of these three sites later **and** at or
above the peak threshold. The 62-step cutoff is at the site
tested. A visit to an earlier reference site takes extra steps
to continue to $p$. Thus one cannot impose that same deadline
unmodified on every earlier site.

The [[../wiki/theory/g2_divergence/L16211_meetings_on_specified_rises/_proof|independent count]]
settles the residual question by combining the reverse tree
with a separate forward search above its cutoff. It also
counts all the peak minimizers.
