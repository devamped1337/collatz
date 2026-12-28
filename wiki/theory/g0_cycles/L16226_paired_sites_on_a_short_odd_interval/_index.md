---
name: theory/g0_cycles/L16226_paired_sites_on_a_short_odd_interval
desc: |
  If the greatest odd site is less than ten times
  the least, all x paired with 8x+1 are 71 modulo 96.
  Their count gives a superlinear lower bound on the excess
  of the maximum over nine times the minimum.
tags: []
sources: []
id: L16226
statement: |
  For a positive integer shortcut cycle of least period n
  and odd count k let m,M be the least and greatest odd
  sites. Assume M<10m. Let J count the odd sites x such that
  8x+1 also occurs. Then J>=gcd(n,k)-1. All such x are
  71 mod 96 and 9x+2<=M. If J>=2 then
  M-9m-2>=96 min(J^2,(3^141 J)^(200/149)), hence
  M-9m-2>=96 J^2 for 2<=J<=3^287. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/g0_cycles/L16226_paired_sites_on_a_short_odd_interval

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L16226_paired_sites_on_a_short_odd_interval/_proof|_proof]]: The sign change supplies the pairs. Forward congruences
space their lower sites. Counting both histories bounds
the number of residues that can occur.

[[theory/g0_cycles/L16226_paired_sites_on_a_short_odd_interval/evidence/_index|evidence/]]: Small minima, forward classes, and the integer powers
in both path counts.

***

**One residue modulo 32 remains after five forward steps.**
Two backward histories then give the spacing in terms
of the number of pairs.

## Statement

Take a positive integer cycle of the shortcut $T$ with
least period $n$ and $k$ odd sites. Let $m,M$ be their
least and greatest values. Suppose $M<10m$ and put
$$
           J=\#\{x\text{ odd on the cycle}:8x+1
                             \text{ is on the cycle}\}.
$$
Then $J\ge\gcd(n,k)-1$. Every such $x$ satisfies
$x\equiv71\bmod96$ and $9x+2\le M$. If $J\ge2$, then
$$
              M-9m-2\ge96\min\{J^2,(3^{141}J)^{200/149}\}.
$$
The first term wins through $J=3^{287}$. The right side
is increasing, so one may substitute any lower bound
for $J$ that is at least two.

## What it does not give

The bound does not exclude a single pair or apply to
wider cycles. The square-root estimate fails at depth
591 for the enlarged set of histories. That failure
says nothing about existence of the pairs.

## What was on file and what is new

Muralidhara Subbarao
[[../library/subbarao_2026_collatz_companion/theorem_12_4|Theorem 12.4]]
uses the two histories for the aligned shifts, with a
factor 12 and a saving of 62 powers of three in the count.
His proof counts all pairs. We use a stronger forward
restriction, a longer prefix, and a direct small-size test.
The shift argument is also in
[[theory/g0_cycles/L15927_spacing_at_cycle_crossings/_index|L15927]].
When $8M\le75m$, its explicit bound is often stronger
for small $J$ and should be used alongside this one.

## Standing

Proved by integer estimates and finite computation, tier 0.
The argument includes the crossing proof and needs no
earlier numerical exclusions.
Independent mathematical readers (GPT-6) checked the
two histories and the finite counts, including the saving
from the last partial block.

## How to verify

Check the first five images from $x$ and $9x+2$, the
multiplicities at equal states, and the choice of only
one initial interval for all complete blocks.
The [[theory/g0_cycles/L16226_paired_sites_on_a_short_odd_interval/evidence/_index|counts]]
run both cutoffs.

## Roadmap

A stronger large-$J$ exponent would follow from a
uniform improvement on the single-history continuation
bound or a bound retaining both histories past the prefix.
