---
name: theory/models_computation/tao_power_rate/L15641_even_layers_at_positive_targets
desc: |
  At positive targets in an explicit growing range, counting
  every visit with a fixed number of even departures and an
  odd budget gives a next-level factor at most 15/8 from
  depth 40. The same comparison fails at some small depths.
tags: []
sources: []
id: L15641
statement: |
  For positive T(2v)=v, T(2v+1)=3v+2 and positive integer y
  let C_y(d,j) count pairs (x,n) of a positive start and a
  nonnegative duration with T^n x=y and exactly d even and
  at most j odd departures. Allow j in {0,1,...,infinity}.
  For every integer d>=40 put s=floor((d-40)/25). If
  log_3(2y+1)<=6*2804^s/(1+s), then 8 C_y(d+1,j)<=15 C_y(d,j)
  for every j. At y=1 and j=3 the counts for d=2 and d=3
  are 3 and 6 respectively. [map: shortcut T]
status: proved
tier: 0
depends_on: [L15640]
created: 2026-12-26T23:04:21Z
updated: 2026-12-26T23:04:21Z
---

# theory/models_computation/tao_power_rate/L15641_even_layers_at_positive_targets

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15641_even_layers_at_positive_targets/_proof|_proof]]: Change the sign of the inverse coordinate, stop the
spacing argument at the last available depth, and
charge all remaining thresholds at that depth. Split
off the trailing odd departures of a general visit.

[[theory/models_computation/tao_power_rate/L15641_even_layers_at_positive_targets/evidence/_index|evidence/]]: Compare all bounded forward visits with a split by the
final odd run and with individual inverse steps. Test
the ratio on complete residue tables at three depths.

***

**The positive shortcut has the same $15/8$ comparison
for all visits once the depth is large enough relative
to the target.**

## Statement

Let $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers.
For $y\ge1$ write $C_y(d,j)$ for the number of pairs
$(x,n)$ with $x\ge1$, $n\ge0$, $T^n x=y$, exactly $d$
even departures, and at most $j$ odd departures. Count
different durations separately. For integers $d\ge40$ put
$s=\lfloor(d-40)/25\rfloor$. Then
$$
 \log_3(2y+1)\le\frac{6\cdot2804^s}{1+s}
 \quad\Longrightarrow\quad
 C_y(d+1,j)\le(15/8)C_y(d,j)
 \quad(j=0,1,\ldots,\infty).
$$
At smaller depths $C_1(2,3)=3$ and $C_1(3,3)=6$.

## What it says

This includes every fixed positive target and all targets
up to $\exp(Kd)$ for any fixed $K>0$ once $d$ is large
enough in terms of $K$. There is no coprimality condition
on the target.

## What it does not give

The assertion concerns all visits. A comparison restricted
to first visits, at an exact odd count, or without a target
size condition would need a separate proof.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15025_patterns_of_a_random_predecessor/_index|L15025]]
gives exponential rates at prescribed duration and count.
[[theory/models_computation/tao_power_rate/L15430_weighted_inverse_counts_at_positive_targets/_index|L15430]]
estimates weighted counts at positive targets. Here the even
count changes by one at a common odd budget. The reflected
comparison alone would give neither the stated range of
targets nor the sum over final odd runs.

**The search behind "new".** On 2026-12-26 the ledger, nearby
theory, research pages, and library cards were checked for
positive targets, inverse words, even departures, and odd
budgets. No outside literature search was made.

## Standing

Proved, tier 0. A working argument for the reflected count
also supplied this extension. A Codex (GPT-6) reader independent
of the working argument's writer and the card author read
the derivation, checked the remaining thresholds, and reproduced
the small-depth example. The Codex (GPT-6) card author derived
the transfer to negative coordinates, the additional charge,
and the sum over all final runs, and checked these calculations
by integer enumeration. No independent verification record
is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L15640_reflected_counts_with_an_odd_budget/_index|L15640]]
at tier 0 supplies the spacing bound, the finite lower table,
and the score inequality at all nonzero coordinates from
distance 24. Its proof and both tables were derived and
checked by the card author.

## How to verify

In the [proof](_proof.md) check the last available distance
at both depths $d,d-2$. Check that removing the final odd
run leaves the same set of indices for both counts. The
[[theory/models_computation/tao_power_rate/L15641_even_layers_at_positive_targets/evidence/_index|integer checks]]
compare all visits with two inverse recursions and test
the ratio at the first two target ranges.

## Roadmap

The stated target range and depth bound are proved.
Lowering the depth cutoff in general would require
an argument that accounts for the example at one.
