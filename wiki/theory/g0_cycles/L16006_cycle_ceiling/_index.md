---
name: theory/g0_cycles/L16006_cycle_ceiling
desc: |
  A partition of the dates on a lap gives the ceiling
  condition using descent below 294912. Five shifts give
  a bound below one on the sum of the 51/52 powers of
  the odd-site corrections over all extra cycles. A
  two-ended word count gives explicit entropy tails.
tags: []
sources: []
id: L16006
statement: |
  For T(x)=x/2 on even and (3x+1)/2 on odd positive
  integers put lg=log_2, theta=lg 3, h=H_2(1/theta)
  with binary entropy H_2. Count cycles C other than
  {1,2} once each. Let S,p be their least period and
  odd count, eta_C=S-p theta. On their union put
  B_s(Y)=sum over odd x>=Y of (lg(1+1/(3x)))^s.
  (a) Cycles with min C>=294912 have total eta_C
  <=0.961961093871. Every smaller positive start
  reaches one. Thus S=ceil(p theta).
  (b) Every positive start below M=9*2^30 reaches one.
  Every C has min C>M, p>=190537 and S>=301994.
  Sum_C eta_C=B_1(M)<0.385966377024633 and
  sum_C eta_C^(51/52)<=B_(51/52)(M)<0.995353122642496.
  (c) For Y>=1 and h<=s<=1 write
  D_n=2^((h-s)n) min(1,(2^(n+1)/Y)^(1/4)).
  Then B_s(Y)<=4 sum_(n>=33) D_n and
  B_s(Y)<=2*10^18 sum_(n>=33) n^(-3/2) D_n.
  In particular sum_C eta_C^h<=B_h(1)<infinity.
  As r tends to infinity B_h(2^r)=O(r^(-1/2))
  and for h<s<=1 B_s(2^r)=O_s(2^(-(s-h)r) r^(-3/2)).
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T06:33:17Z
updated: 2026-12-27T06:38:41Z
---

# theory/g0_cycles/L16006_cycle_ceiling

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L16006_cycle_ceiling/_proof|_proof]]: Partition a lap by adding a variable lookahead to the
date. Count positive remainders by parity prefixes and
sorted suffix weights. Two barriers on tilted words give
the summable factor at the entropy exponent.

[[theory/g0_cycles/L16006_cycle_ceiling/evidence/_index|evidence/]]: Check the two descent ranges, the short ceiling bound, the
weighted sums for powers one and 51/52 and the constants
used in the entropy and period estimates. Test the integer
hypotheses on edited maps and odd-denominator cycles.

***

**The odd sites of all extra cycles together contribute less
than one even after each binary logarithmic correction is
raised to the power $51/52$.**

## Statement

Use $T(x)=x/2$ on even positive integers and $(3x+1)/2$ on
odd ones. Put $\lg=\log_2$, $\theta=\lg3$, and count each
cycle $C$ other than $\{1,2\}$ once, up to rotation. In
one least period $S$ let $p$ count the odd sites and put
$\eta_C=S-p\theta$. For their union of odd sites $P$ put
$$
 c(x)=\lg(1+1/(3x)),\qquad
 B_s(Y)=\sum_{x\in P,\ x\ge Y}c(x)^s.
$$

**(a)** Over cycles with $\min C\ge N=9\cdot2^{15}=294912$
the sum of $\eta_C$ is at most $0.961961093871$. Every
positive start below $N$ reaches one. Hence for every $C$,
$$
 0<\eta_C<1,\qquad S=\lceil p\theta\rceil .
$$

The omitted trivial cycle also satisfies the ceiling,
with $p=1$ and $S=2$.

**(b)** Every positive start below $M=9\cdot2^{30}$ reaches
one. Every $C$ satisfies $\min C>M$, $p\ge190537$, and
$S\ge301994$. Over all these cycles,
$$
 \begin{aligned}
 \sum_C\eta_C&=B_1(M)<0.385966377024633,\\
 \sum_C\eta_C^{51/52}&\le B_{51/52}(M)<0.995353122642496.
 \end{aligned}
$$

**(c)** Set $\kappa=1/\theta$ and
$h=-\kappa\lg\kappa-(1-\kappa)\lg(1-\kappa)$, so
$0.94995552<h<0.94995553$. For $Y\ge1$ and $h\le s\le1$ put
$$
 D(n,Y,s)=2^{(h-s)n}\min(1,(2^{n+1}/Y)^{1/4}).
$$
Then
$$
 \begin{aligned}
 B_s(Y)&\le4\sum_{n\ge33}D(n,Y,s),\\
 B_s(Y)&\le2\cdot10^{18}\sum_{n\ge33} n^{-3/2}D(n,Y,s).
 \end{aligned}
$$
In particular $\sum_C\eta_C^h\le B_h(1)<\infty$. As
$r\to\infty$,
$$
 B_s(2^r)=
 \begin{cases}
 O(r^{-1/2}) & s=h,\\
 O_s(2^{-(s-h)r}r^{-3/2}) & h<s\le1 .
 \end{cases}
$$

## What it says

The lookahead from an odd site varies with its size.
Adding that lookahead to the date partitions the dates
of the lap. This lets the proof subtract the weight of
future sites without overcounting. Part (a) needs only
a direct descent check and binomial sums. Part (b) uses
five translations of the same partition. Part (c)
tests both ends of a word. It counts even the high sites
of cycles with minimum below $Y$.

## What it does not give

The bounds allow infinitely many cycles with small positive
excesses. The sums exclude repeat traversals of a lap and
all nonperiodic paths. The entropy exponent marks the end
of the elementary estimate here. No optimality is asserted.

## What was on file and what is new

[[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_index|L13628 (1a)]]
gives the ceiling condition using descent below $2^{24}$.
[[theory/g0_cycles/L15502_cycles_and_escaping_components/_index|L15502]]
gives a smaller ordinary total, below $0.136923$ even with
a contribution from escaping components. The larger
$2^{40}$ check in
[[theory/g0_cycles/unit_support/L14485_twenty_odd_primes/_index|L14485]]
also gives stronger period bounds. The point of (a) is
the smaller check. In (b) the same count bounds both
the ordinary total and a fractional power sum explicitly.

For comparison, the interval bound of
[[theory/g2_divergence/L15440_weighted_projections_of_parity_windows/_index|L15440]]
applies to the entire periodic set since every iterate
permutes it. With its Subspace Theorem input and an
ineffective exponent $a<0.905947$, summing over octaves
gives the faster $B_s(Y)\ll_s Y^{a-s}$ for $s\ge h$.
Likewise the count for denominator one in
[[theory/g0_cycles/L15441_cycle_counts_by_logarithmic_gap/_index|L15441]]
with that input already implies summability of $\eta_C^h$.
Indeed $\eta_C\ln2$ is its gap, and the contribution of
$2^{-j-1}<\eta_C\le2^{-j}$ is $O(2^{(a-h)j})$ for $j\ge0$.
Part (c) supplies elementary bounds with constants, including
at equality where the first displayed series diverges.

## Standing

Proved at tier 0. The statement and argument come from
working notes on global excess bounds for positive cycles.
Two separate GPT-6.3 Astra readers, distinct from the
source writer and the card author, examined the source
argument. One checked the two numerical bounds and
the recurrence. The other checked the endpoint, period
bounds, and controls. These were separate mathematical
reads, with no claim of independent verification of the
final text. The card author derived the [proof](_proof.md)
from the shortcut rule and the accompanying integer
checks, including the prefix and suffix count and both
barrier estimates. The numerical totals require the full
program.
The comparisons above are context only.
No external verification interval is assumed. No
independent verification record is filed.

## How to verify

From the repository root run

```sh
uv run --no-sync python wiki/theory/g0_cycles/L16006_cycle_ceiling/evidence/main.py
```

The [evidence page](evidence/_index.md) distinguishes the
quick checks from the full descent and sum certificates.
In the proof check the subtraction over complete laps
before restricting by height, and the separate estimates
for the two ends and the middle of the word.

## Roadmap

The
[[research/g0_cycles/cycle_margin_block_balances/_index|block balance approach]]
also estimates the collective margin, using a larger
assumed floor. To settle
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]]
one must still exclude cycles satisfying the ceiling
condition. The partition requires a return, so
[[theory/spine_potential/L529_no_divergent_orbit/_index|L529]]
also remains open.
