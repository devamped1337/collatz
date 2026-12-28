---
name: theory/models_computation/tao_power_rate/L15737_entropy_across_the_gap_threshold/evidence
desc: |
  Count unit solutions in the collision argument. Check
  the transformed output across every pair of cuts and
  the conditional laws at fixed total.
tags: []
sources: []
created: 2026-12-27T07:43:02Z
updated: 2026-12-27T07:43:02Z
---

# theory/models_computation/tao_power_rate/L15737_entropy_across_the_gap_threshold/evidence

[[theory/models_computation/tao_power_rate/L15737_entropy_across_the_gap_threshold/_index|..]]

[[theory/models_computation/tao_power_rate/L15737_entropy_across_the_gap_threshold/evidence/main.py|main.py]]: ...

***

Run from the repository root with Python and the shared tools.
The full check takes a few seconds.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15737_entropy_across_the_gap_threshold/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15737_entropy_across_the_gap_threshold/evidence/main.py --quick
~~~

These are integer checks of finite identities in the
[[theory/models_computation/tao_power_rate/L15737_entropy_across_the_gap_threshold/_proof|proof]].
They do not establish the relative entropy inequality,
the accounting for skipped digits, or any asymptotic rate.

## Collisions

For each $1\le b\le6$ (quick mode through four), form
the first $2\cdot3^{b-1}$ powers of two, starting with
one. Check they give all units modulo $3^b$. For each
unit input difference and every noise difference,
count the multipliers giving equality. Require one
exactly for unit noise differences and zero otherwise.
For all triples of digit weights in $\{0,\ldots,5\}$,
check the bound $2/3$ on disagreement of two draws
after clearing denominators, with equality exactly at
equal weights. The zero triple checks only the algebra.

## Records

Enumerate all positive compositions with total through
13 (quick mode through nine). Compute each numerator
directly from the cut positions. Check the binary
valuations in reverse order and the final numerator
one. For every split into three nonempty pieces compute
their numerators separately by the affine recursion.
Check both exact divisions in (8) and the congruence
after including the carry.

For each total, length, and digit index compare the
joint counts of the first gap and remaining record
after removing it to the counts of the current gap
and preceding record, as used in (14). Count prefix
completions by enumeration and by the binomial formula
behind (13). Check that the conditional entropy of a
gap given its predecessors is nonincreasing. For prefix
counts $c$ in a layer of size $N$, the prefix entropy
is $\log_2 N-N^{-1}\log_2\prod c^c$. Thus log convexity
of the successive products checks this by integers.

| Check | Quick | Full |
| --- | ---: | ---: |
| Input and noise difference pairs | 4,920 | 398,580 |
| Unit solutions | 3,280 | 265,720 |
| Compositions | 511 | 8,191 |
| Splits | 2,815 | 114,687 |
| Digit indices across layers | 165 | 455 |
