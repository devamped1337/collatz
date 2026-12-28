---
name: theory/g0_cycles/L16185_incoming_cost_of_periodic_sites
desc: |
  The sum of the binary excesses of all extra cycles to
  power 49/50 is below 0.94. The proof maximizes over
  incoming odd paths and charges three sets of forward
  dates. It checks descent on units below 3^13 times 2^18.
tags: []
sources: []
id: L16185
statement: |
  Use T(2v)=v and T(2v+1)=3v+2 on positive integers.
  Every start prime to three below M=3^13 times 2^18
  reaches one. Take all cycles C other than {1,2} once
  up to rotation. Let S be the least period of C, p its
  odd count, m its minimum and eta_C=S-p log_2 3. Write
  c(x)=log_2(1+1/(3x)) for odd x. Then
  sum_C eta_C < 0.148681124878 and
  sum_C eta_C^(49/50) <= sum_C sum_(x odd in C) c(x)^(49/50)
  <= 2573312959/2740000000 < 0.94.
  Every such C has m>M, p>=190537, S>=301994,
  S=ceil(p log_2 3). [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T11:49:16Z
updated: 2026-12-27T11:55:10Z
---

# theory/g0_cycles/L16185_incoming_cost_of_periodic_sites

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L16185_incoming_cost_of_periodic_sites/_proof|_proof]]: Unit descent, incoming odd paths, three forward clocks and explicit excess sums.

[[theory/g0_cycles/L16185_incoming_cost_of_periodic_sites/evidence/_index|evidence/]]: Check unit descent, the incoming scores, three forward clocks
and the ordinary and fractional powers of the cycle excess.

***

**The binary excesses of all extra cycles have a sum below
$0.94$ even after raising each to the power $49/50$.**
The bound also holds when each odd site's contribution
is raised to that power separately.

## Statement

Use $T(2v)=v$ and $T(2v+1)=3v+2$ on positive integers.
Every start prime to three, even or odd, below
$M=3^{13}2^{18}=417\,942\,208\,512$ reaches one.

Take all cycles $C$ other than $\{1,2\}$ once up to rotation.
Let $S$ be the least period, $p$ its odd count and $m$ the
least site. Put $\eta_C=S-p\log_2 3$ and
$c(x)=\log_2(1+1/(3x))$ for odd $x$. Then
$$
 \sum_C\eta_C<0.148681124878,\qquad
 \sum_C\eta_C^{49/50}
 \le\sum_C\sum_{x\in C,\ x\ {\rm odd}}c(x)^{49/50}
 \le\frac{2573312959}{2740000000}<0.94 .
$$
On each such cycle
$$
 m>M,\qquad p\ge190537,\qquad S\ge301994,\qquad
 S=\lceil p\log_2 3\rceil .
$$

## What it says

For each odd site, maximize the sum of reciprocal ratios
along incoming odd paths of depth ten and eleven. The
difference of these maxima gives a weight modulo $3^{12}$
after rounding. Summing over a lap cancels the depth-ten
terms because each odd site has exactly one predecessor
on the odd lap.

Three ways of partitioning the forward dates then reduce
the weight. Five additional parity bits constrain which
weights can occur together. Keeping the contributions
separate by size allows a second estimate with a fractional
power, where the larger sites receive relatively more weight.

## What it does not give

A small positive excess is compatible with both sums. The
argument needs complete laps, so it does not apply to a
nonperiodic escaping trajectory.

## What was on file and what is new

[[theory/g0_cycles/unit_support/L14485_twenty_odd_primes/_index|L14485]]
checks all starts below $2^{40}$ and gives larger period
floors.
[[theory/g0_cycles/L15502_cycles_and_escaping_components/_index|L15502]]
bounds the ordinary sum below $0.136923$ in binary units
even with additional nonnegative contributions from escape.
The independent calculation here gives a numerical bound
at $49/50$. An upper bound for the first power alone does
not imply it, since each $0<\eta_C<1$ increases under this
change of exponent.

## Standing

Proved, tier 0. The [proof](_proof.md) derives the unit
descent, the incoming weights and both sums from the working
note *Periodic Collatz sites from two directions*, sections
1 and 6 to 8 and the supplement. A GPT-6.3 Astra reader
independent of the source and card writers checked the
source argument and traced the verifier, taking the finite
outputs as inputs. That reading did not include a replay
or verification of this rewrite.

**Dependency roles.** The proof requires no other claim.
The descent sieve and the mass calculation are included.

## How to verify

Check the induction on units and the bound on omitted
predecessor gaps. In the incoming correction use $200W<2M$
with $W=10^7$. From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L16185_incoming_cost_of_periodic_sites/evidence/main.py
~~~

The [finite checks](evidence/_index.md) include the padded
last block. Of the $901\,450\,077$ selected starts at or
above $2^{16}$, $25\,450$ lie at or above $M$. Check all
four contributions individually and the weight increments
beyond index 177 in the fractional estimate.

## Roadmap

Excluding every extra cycle as in
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]]
would follow from a zero upper bound for either sum. The
positive bounds leave open even a single extra cycle.
