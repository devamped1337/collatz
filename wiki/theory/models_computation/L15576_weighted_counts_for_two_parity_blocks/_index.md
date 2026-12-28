---
name: theory/models_computation/L15576_weighted_counts_for_two_parity_blocks
desc: |
  Four bounds count starts for the two parity blocks 101
  and 110. The exponent for infinite words is 0.262768. A
  shorter test gives 0.264721 at the deadline of L15363(b).
tags: []
sources: []
id: L15576
statement: |
  Fix an odd integer c. For a real interval I of length X>=2
  put h=ceil(log_8 X). Let T_c halve an even integer and
  send an odd x to (3x+c)/2. For each (a,b) in
  {(1311,269441),(1363,264721),(1400,262996),(1430,262768)}
  take N=floor(ah/1000). At most O_c(X^(b/10^6)) positive
  integers in I have their first 3N departure parities in
  {101,110}^N. No endpoint parity is imposed. This includes
  infinite words. The constants are uniform in I and ineffective.
  The finite bounds cannot be uniform in c. For fixed c the
  reciprocals of all infinite followers, with zero adjoined,
  have upper box dimension at most 262768/1262768.
  [map: shortcut T_c, ordinary T at c=1]
status: proved
tier: 0
depends_on:
  - L15363
created: 2026-12-26T20:17:45Z
updated: 2026-12-26T20:17:45Z
---

# theory/models_computation/L15576_weighted_counts_for_two_parity_blocks

[[theory/models_computation/_index|..]]

[[theory/models_computation/L15576_weighted_counts_for_two_parity_blocks/_proof|_proof]]: Alternate chunks between two groups and count collisions
within each. Use common cuts for all digit weights in
each application of the projection inequality.

[[theory/models_computation/L15576_weighted_counts_for_two_parity_blocks/evidence/_index|evidence/]]: Recompute four integer upper bounds for the fixed trees.
Check the scalar inequalities and the exact weights of
signed differences in finite examples.

***

**Four finite tests count starts that follow the two parity
blocks $101$ and $110$.** The longest gives exponent $0.262768$.

## Statement

Fix an odd integer $c$. On the integers set $T_c(x)=x/2$ for
even $x$ and $T_c(x)=(3x+c)/2$ for odd $x$. Let $I$ be a real
interval of length $X\ge2$ and $h=\lceil\log_8 X\rceil$. For
each row take $N=\lfloor a h\rfloor$. Count the positive
integers $x\in I$ whose departure parities at dates
$0,\ldots,3N-1$ are a concatenation of $N$ blocks in
$\{101,110\}$, with 1 odd. No parity is prescribed at
date $3N$.

The count is $O_c(X^b)$ with the following pairs.

| $a$ | $b$ |
| ---: | ---: |
| 1.311 | 0.269441 |
| 1.363 | 0.264721 |
| 1.400 | 0.262996 |
| 1.430 | 0.262768 |

Write $F_c$ for the set of positive starts satisfying the block
condition forever. Then
$$
 \#(F_c\cap I)\ll_c X^{0.262768},\qquad
 \overline{\dim}_{\rm B}\big(\{0\}\cup\{1/x:x\in F_c\}\big)
 \le \frac{262768}{1262768}<0.208089 .
$$
The constants are uniform in the interval and ineffective.
They cannot be uniform in $c$ for the finite tests.

## What it says

The estimates apply to the ordinary shortcut map at $c=1$.
A longer observation gives more congruence information.
For example, at the deadline in
[[theory/models_computation/L15363_two_confined_power_counts/_index|L15363(b)]]
the second row applies. The fourth needs more blocks.

## What it does not give

The test is for these two blocks, with a fixed offset.
The count does not exclude an individual infinite follower.
A word ending in $101$ need not end at an odd state, so the proof
uses the coding only on a shorter prefix ending at the start
of another block.

## What was on file and what is new

[[theory/models_computation/L15363_two_confined_power_counts/_index|L15363(b)]]
gives $0.277801$ at a deadline between $1.363h-1$ and
$1.364h$. The four bounds here use a fixed tree of projections
on differences of blocks. The exponents at $1.311$ and $1.363$
come from changing the projection rank while keeping the
same rule for choosing cuts.

The lower bound $0.2775$ of
[[theory/models_computation/burst_compression/L13722_folded_tapered_three_step_counts_and_centered_power_exceedance/_index|L13722(b)(ii)]]
concerns separate nonnegative Fourier majorants on disjoint
middle blocks and a tapered terminal block. Here the pair
count keeps both the first word and its difference from the
second. Each split weights them together. This places the
calculation outside the class in that lower bound.

**The search behind "new".** A repository search on 2026-12-26
covered the theory and research pages, library and paper
for the two blocks, the confined powers estimates and the
decimal prefixes $0.27780$, $0.27016$, $0.26944$, $0.26472$,
$0.26299$ and $0.26276$. The comparison concerns this corpus.
No external priority is claimed.

## Standing

Proved at tier 0, recorded by Plasma AI. The fixed tree
argument and the two longer calculations come from a
working text. The two shorter calculations use the same
recursion. The four numerical bounds require the full
integer check. There is no formal proof or independent
verification record for this card.

**Dependency roles.** At tier 0, L15363 supplies
[[theory/models_computation/L15363_two_confined_power_counts/separation|the separation lemma (S)]],
the coding and the example with varying offset in
[[theory/models_computation/L15363_two_confined_power_counts/_proof|the proof of L15363]].
Its numerical count is used only for comparison.

## How to verify

Read the [[theory/models_computation/L15576_weighted_counts_for_two_parity_blocks/_proof|proof]]
and the [[theory/models_computation/L15576_weighted_counts_for_two_parity_blocks/evidence/_index|replay instructions]].
Run the full check from the repository root.

~~~sh
uv run --no-sync python wiki/theory/models_computation/L15576_weighted_counts_for_two_parity_blocks/evidence/main.py
~~~

## Roadmap

Can one obtain the last exponent at the second deadline?
The proof requires each cut to be common to all coordinates.
Choosing cuts separately after the weights are known would
require another inequality.
