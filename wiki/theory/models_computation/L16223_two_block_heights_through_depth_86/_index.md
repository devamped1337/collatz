---
name: theory/models_computation/L16223_two_block_heights_through_depth_86
desc: |
  Enumeration of the two blocks 110 and 101 with a
  separate test for each upper endpoint. Exactly one
  positive height through 4^86 lasts 86 steps.
tags: []
sources: []
id: L16223
statement: |
  For the positive heights 8h'=9h+s with digits s=0,1 let
  P_n count starts in [3,4^n] surviving n steps and M_n be
  the least surviving positive height. For 1<=n<=73 there
  are 27 zeros and max P_n=5, only at n=16 and 64. For
  74<=n<=86 the counts are 0,0,0,1,0,0,0,0,0,2,1,1,1.
  M_85=390969783458548687577724344541100016875774565447800,
  M_86=3612231423092690366171444289046368049025785586798648,
  M_87>4^86. [map: positive 9/8 paths, shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/models_computation/L16223_two_block_heights_through_depth_86

[[theory/models_computation/_index|..]]

[[theory/models_computation/L16223_two_block_heights_through_depth_86/_proof|_proof]]: Why the four-list search includes every admissible
height, why it counts once, and how the cutoffs work.

[[theory/models_computation/L16223_two_block_heights_through_depth_86/evidence/_index|evidence/]]: Recompute the populations and the record heights
using integer comparisons only.

***

**There is one surviving height at the last cutoff.**
It fails on step 87.

## Statement

For $8h'=9h+s$ on positive integer heights, with
$s\in\{0,1\}$, put
$$
 P_n=\#\{3\le h\le4^n:h\text{ admits }n\text{ steps}\}.
$$
Write $M_n$ for the least positive height admitting $n$
steps. The first $86$ counts, in order, are

```
01210111100421253112
11100010101101011101
00001001210121010211
11051021001000001000
002111
```

The maximum is five, attained only at 16 and 64. There
are 27 zeros through 73. The last two minima are
$$
\begin{aligned}
 M_{85}&=390969783458548687577724344541100016875774565447800,\\
 M_{86}&=3612231423092690366171444289046368049025785586798648.
\end{aligned}
$$
In particular $M_{87}>4^{86}$.

## Application

These heights encode the shortcut blocks $110,101$.
In the follower coordinate the least start is
$E(n)=M_n+1$. Long survival at one cutoff does not imply
any continuation beyond it.

## What was on file and what is new

Muralidhara Subbarao
[[../library/subbarao_2026_collatz_companion/section_7_3|Section 7.3]]
reports statistics through depth 73 and distinguishes testing
the witness at 85 from verifying the exclusion below it. The
[[research/kills_and_linear_floor/open_leads|follower calculation]]
gives $E(85)$ and the lower bound $E(86)\ge2^{170}$.
A separate four-list enumeration recovers both results
and supplies the exact minimum at 86.

## Standing

Proved by finite computation, tier 0. The search uses
only residue arithmetic. The implication for $M_{87}$
also needs one direct test of the last surviving height.
An independent reader (GPT-6) checked the residue search,
the interpretation of the cutoffs, and the full computation
through depth 86.

## How to verify

The [[theory/models_computation/L16223_two_block_heights_through_depth_86/evidence/_index|full check]]
recomputes all 86 counts. The short run stops at 73.

## Roadmap

The [[theory/models_computation/L16218_longest_chains_of_two_blocks/_index|longest chain]]
criterion concerns arbitrarily large rows. These counts
give no asymptotic bound.
