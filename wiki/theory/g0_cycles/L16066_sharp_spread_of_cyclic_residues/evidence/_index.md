---
name: theory/g0_cycles/L16066_sharp_spread_of_cyclic_residues/evidence
desc: |
  A 300-cell enclosure tests all short intervals for the two
  six-step patterns. Exact carry computations include every
  subcritical binary word with a one through length 13.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g0_cycles/L16066_sharp_spread_of_cyclic_residues/evidence

[[theory/g0_cycles/L16066_sharp_spread_of_cyclic_residues/_index|..]]

[[theory/g0_cycles/L16066_sharp_spread_of_cyclic_residues/evidence/main.py|main.py]]: ...

***

Run from the repository root with

```sh
uv run --no-sync python wiki/theory/g0_cycles/L16066_sharp_spread_of_cyclic_residues/evidence/main.py
```

Both modes use integers, the Python standard library, and the
repository evidence helpers. Allow a few seconds. Add `--quick`
to reduce the word and multiplier ranges.

## Short intervals

This checks the [hand proof](../_proof.md) by a different method.
Scale the unit interval by 300 and use cells $[i,i+1)$. A spread
at most $83/300$ fits in 84 consecutive cells. Indeed the least
and greatest cell indices differ by at most 83. Extend at the
ends if necessary. Both modes test all 217 possible windows.

A branch takes a scaled point $v$ to $(mv+300d)/2$ for
$(m,d)=(1,0),(1,1),(3,-2),(3,-1),(3,0),(3,1)$.
Insert a directed edge labeled $(m,d)$ to every cell meeting
the image interval. Its endpoints before division by two are
$mi+300d$ and $m(i+1)+300d$, with the right endpoint excluded.
Restrict to each window and find all strongly connected components
by closing reachability under each intermediate vertex. A cyclic
path must stay in one component.

Keep components with an internal $m=1$ edge and at least two
centers on internal edges, as required by Section 1 of the proof.
There are six such window-component pairs in each orientation.
For each pair the program assigns phases modulo six, starting at
an internal zero edge. Every internal edge must advance one phase
and have the corresponding branch label of the displayed cycle
or its reflection. This tests every possible path in the enclosure,
even though some graph walks need not be realizable.

## Direct examples and carries

Compute both branch patterns modulo 179 from their residues.
Test the constant-multiplier two-cycles for $1\le b\le100$
(quick mode through 9), the noncanonical path modulo 13, and
the exact canonical residues for $001101$ modulo 37.

For every binary word of length 1 through 13 (quick mode through
8) with $K\ge1$ and $2^N>3^K$, compose each rotation separately.
Check the residue congruences, vanishing exactly for the trivial
words in this range, and the strict bound $s>83/300$ otherwise.
The counts are $13{,}509$ and $397$, respectively, obtained by
summing $\binom{N}{K}$ over these ranges. No finite census
establishes the exclusion of another positive cycle.
