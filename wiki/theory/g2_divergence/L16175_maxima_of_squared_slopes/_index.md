---
name: theory/g2_divergence/L16175_maxima_of_squared_slopes
desc: |
  The squared slope mass has a unique maximum at each return
  depth from one through 123. The orbit of 27 supplies the
  maximizing sites from depth 14 through 40. One wins at all
  other depths in the range. A bound for each rival controls
  the omitted starts.
tags: []
sources: []
id: L16175
statement: |
  For positive odd x let g(x)=v_2(3x+1), F(x)=(3x+1)/2^(g(x))
  and G_m(x)=sum_{i<m} g(F^i x). For each positive odd y put
  P_m(y)=sum_{F^m x=y} 9^m/(4^(G_m(x)) y^2).
  (a) The unique maximizing y among all positive odds is 1
  for 1<=m<=13, F^m(27) for 14<=m<=40 and 1 for 41<=m<=123.
  For 41<=m<=123 its lead over every other site is at least
  145 times 10^(-12). Restricting to starts x<=32767 makes 53
  a maximizer beating 1 at m=85.
  (b) For C=2^28-1 all 134217728 positive odd starts through C
  hit 1. The maximum first date in odd returns is 359, counting
  date zero for x=1. The largest number sharing a first date is
  2363547. For every m>=1 and y!=1 the contribution from x>C
  to P_m(y) is at most 3/(8C)+10/C^2+16*2363547/(15C^2).
  [map: odd return F]
status: proved
tier: 0
depends_on: [L16173]
created: 2026-12-27T10:49:00Z
updated: 2026-12-27T10:55:41Z
---

# theory/g2_divergence/L16175_maxima_of_squared_slopes

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L16175_maxima_of_squared_slopes/_proof|_proof]]: Compute first visits to one and separate routes through 53. A
bound on the starts entering the table in one step gives a
uniform error for each competing site.

[[theory/g2_divergence/L16175_maxima_of_squared_slopes/evidence/_index|evidence/]]: Compare exact squared-slope masses through depth 46, test
the truncation at 85 and bound every rival to one through
depth 123 by first-hit counts.

***

**One wins every comparison from depth 41 through 123. At depth
85, stopping the sum at 32767 instead puts 53 above one.**

## Statement

Use positive odd starts and endpoints. Put $g(x)=v_2(3x+1)$,
$F(x)=(3x+1)/2^{g(x)}$, $G_m(x)=\sum_{i<m}g(F^i x)$ and
$$
 P_m(y)=\sum_{F^m x=y}\frac{9^m}{4^{G_m(x)}y^2}.
$$

**(a) Maxima.** The unique maximizer over all positive odd $y$
is given by the following table.

| Odd returns $m$ | Maximizing site |
|---|---|
| $1\le m\le13$ | $1$ |
| $14\le m\le40$ | $F^m(27)$ |
| $41\le m\le123$ | $1$ |

In the last range $P_m(1)-P_m(y)\ge145\cdot10^{-12}$ for every
$y\ne1$. In the sum restricted to $x\le32767$ at $m=85$, the site
$53$ is a maximizer and beats $1$.

**(b) Omitted mass.** Set $C=2^{28}-1$. All $134217728$ positive
odd starts through $C$ hit one. The largest first date in odd
returns is $359$, using date zero at one. The largest count at
any single first date is $2363547$. For every $m\ge1$ and $y\ne1$,
$$
 \sum_{\substack{x>C\\ F^m x=y}}\frac{9^m}{4^{G_m(x)}y^2}
 \le\frac3{8C}+\frac{10}{C^2}+\frac{16\cdot2363547}{15C^2}.
$$

## What it says

An omitted start entering the table in one step and arriving at
a given rival must enter a single group with a common remaining
time to one. This reduces the error enough to certify depth 123,
where charging the entire source tail would lose the comparison.

## What it does not give

The lower margin in (a) does not locate the smallest true gap.
The comparison stops at depth 123 and gives no eventual leader
or general convergence result.

## What was on file and what is new

[[theory/g2_divergence/L14076_merger_mass_and_first_meetings/_index|L14076]]
bounds peak variation for transported masses with deletions under
its stated hypotheses. The present calculation singles out the
maximizing sites for the squared weights. Its per-rival tail
estimate extends the comparison through depths 106 to 123.

## Standing

Proved, tier 0. The card author developed the [proof](_proof.md)
from working notes on squared slope maxima. It derives the jump
rule and the error bound by splitting omitted starts according to
their first odd image. The numerical conclusions use the full
finite census. A GPT-6.3 Astra reader independent of the source
writer and the card author inspected the source argument and
computation by reading the code. No independent verification
record or formal proof is filed.

**Dependency roles.**
[[theory/g2_divergence/L16173_pressure_and_peak_height/_index|L16173]]
in sections 1 and 2 of its proof supplies the squared weight
identity, the total tail bound and the shortcut parity coding.

## How to verify

Check that jumps record every visit to one or 53. Check the split
at remaining lags two and three and the geometric sum over compatible
parents of one site. From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L16175_maxima_of_squared_slopes/evidence/main.py
~~~

The [finite checks](evidence/_index.md) use exact comparisons before
rounding. The full census takes several minutes with a 512 MiB cache
plus overhead. The quick mode checks depths through 46, the partial
sum at 85 and a small census. It cannot certify the last range.

## Roadmap

To extend the table, sharpen the bound on each rival or enlarge
the census. For [[theory/spine_potential/L529_no_divergent_orbit/_index|L529, exclusion of escape]]
the criterion in L16173 requires decay of the maxima over unbounded
depths.
