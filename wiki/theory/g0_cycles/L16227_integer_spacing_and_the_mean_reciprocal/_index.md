---
name: theory/g0_cycles/L16227_integer_spacing_and_the_mean_reciprocal
desc: |
  Distinct successive odd sites above m have mean
  m/x at most 1/(2 ln 2) minus 1/10 in the limit
  if m grows at most quadratically in their number,
  up to subpowers.
tags: []
sources: []
id: L16227
statement: |
  Suppose x_i are n successive distinct odd positive
  integer sites under x -> (3x+1)/2^v_2(3x+1), all at
  least m, with m going to infinity and m<=n^(2+o(1)).
  Then limsup (1/n) sum_i m/x_i <= 1/(2 ln 2)-1/10.
  For positive integer cycles of least odd period n satisfying
  this growth bound on their odd minimum m, this also
  bounds limsup m(2^(l/n)-3) as n tends to infinity,
  where l is the least shortcut period.
  [map: positive odd Syracuse map]
status: proved
tier: 0
depends_on: []
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/g0_cycles/L16227_integer_spacing_and_the_mean_reciprocal

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L16227_integer_spacing_and_the_mean_reciprocal/_proof|_proof]]: Average a weighted count of windows with fixed
carries, paying for the final level by its width.

[[theory/g0_cycles/L16227_integer_spacing_and_the_mean_reciprocal/evidence/_index|evidence/]]: Test the strict inequalities in the count and
group sample windows by gaps and final height.

***

**A low mean loss would force too many distinct integers
with the same preceding gaps.**

## Statement

Take $n$ successive, pairwise distinct, positive odd
integers $x_i$ under $x\mapsto(3x+1)/2^{\nu_2(3x+1)}$.
Let $x_i\ge m$, with $m\to\infty$ and $m\le n^{2+o(1)}$.
Then
$$
 \limsup\frac1n\sum_i \frac{m}{x_i}
             \le \frac1{2\ln2}-\frac1{10}=0.62134752\ldots .
$$
In particular, for positive integer cycles with least odd period
$n\to\infty$ and odd minimum $m\le n^{2+o(1)}$, write $l$
for the least shortcut period and $X=(2^{l/n}-3)^{-1}$.
The same constant bounds $\limsup m/X$.

## What it does not give

The result neither rules out these cycles nor proves the
growth hypothesis on every cycle. The distinctness assumption
is essential for counting terminal sites by residue.

## What was on file and what is new

Muralidhara Subbarao's
[[../library/subbarao_2026_collatz_companion/proposition_12_2|Proposition 12.2]]
bounds the weighted number of displaced sites. With
$l/n=P/K$ in lowest terms, $K\to\infty$, $P-K\log_2 3\to0$,
and $X\le K^{2+o(1)}$, he obtains $\limsup m/X<0.69651$.
This case is covered here since $m\le X$ and $K\le n$.

[[theory/g0_cycles/L16079_occupation_near_the_cycle_minimum/_index|L16079]]
uses the binary phases of the sites themselves and treats
much faster growth of $m$ on its stated inputs. Combining
these phases with Subbarao's endpoint count gives the
smaller constant under the quadratic growth assumption.

## Standing

Proved, tier 0. The proof uses only elementary counting
and the uniform distribution of an irrational rotation,
for which the needed argument is given there.
An independent mathematical reader (GPT-6) verified the
transfer inequality, its endpoint terms, and the passage
to the mean on positive sites.

## How to verify

Check the two possible carries, the multiplicity of a
terminal level, and the boundary values of the transfer
inequality. The [[theory/g0_cycles/L16227_integer_spacing_and_the_mean_reciprocal/evidence/_index|exact checks]]
include the strict numerical margins.

## Roadmap

The strict exponent margin leaves some room beyond
quadratic growth. The count also drops the intermediate
residue conditions, which could reduce the contribution
of paths of small loss.
