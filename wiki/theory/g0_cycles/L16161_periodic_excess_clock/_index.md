---
name: theory/g0_cycles/L16161_periodic_excess_clock
desc: |
  Four ways to partition the dates on a lap bound the total
  binary excess of all nontrivial cycles below 0.275038819861.
  The calculation uses descent below 3 times 2^33 and counts
  nine extra parity bits at a cut determined by the site.
tags: []
sources: []
id: L16161
statement: |
  Use T(2v)=v and T(2v+1)=3v+2 on positive integers.
  Put M=3 times 2^33 and theta=log_2 3. Every start below M
  reaches one. For each cycle C let S be its least period,
  p its number of odd sites, m its minimum and eta_C=S-p theta.
  Count each cycle once up to rotation. Then
  sum_(C other than {1,2}) eta_C < 0.275038819861.
  Every cycle other than {1,2} satisfies m>M, p>=190537,
  S>=301994 and 0<eta_C<0.275038819861. On every cycle,
  including {1,2}, S=ceil(p theta). [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T10:44:14Z
updated: 2026-12-27T10:55:41Z
---

# theory/g0_cycles/L16161_periodic_excess_clock

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L16161_periodic_excess_clock/_proof|_proof]]: Charge four sets of dates on each lap and bound their total
using binary lifts, translated intervals modulo powers of three,
and a geometric tail. Verify descent below the starting octave.

[[theory/g0_cycles/L16161_periodic_excess_clock/evidence/_index|evidence/]]: Recompute descent below the cycle floor, the period bounds and
all five charges for the total excess. Check the scope of the
odd-step rules on explicit controls.

***

**A descent check below $3\cdot2^{33}$ suffices to put the
sum of the binary excesses of all extra cycles below
$0.275038819861$.** The estimate allows infinitely many
cycles in the sum.

## Statement

Use $T(2v)=v$ and $T(2v+1)=3v+2$ on positive integers.
Put $M=3\cdot2^{33}=25\,769\,803\,776$ and $\theta=\log_2 3$.
Every positive start below $M$ reaches one.

For a cycle $C$ let $S$ be its least period, $p$ the number
of odd sites in that period, $m$ the minimum and
$\eta_C=S-p\theta$. Count each cycle once up to rotation.
Then
$$
 \sum_{C\ne\{1,2\}}\eta_C<0.275038819861 .
$$
Every cycle other than $\{1,2\}$ satisfies
$$
 m>M,\qquad p\ge190537,\qquad S\ge301994,\qquad
 0<\eta_C<0.275038819861 .
$$
Every cycle, including $\{1,2\}$, has $S=\lceil p\theta\rceil$.

## What it says

For an odd site $x$ the term $\log_2(1+1/(3x))$ measures
the correction to the multiplier $3/2$. These terms sum to
$\eta_C$ on a lap. At date $i$ write $n_i=\lfloor\log_2(x_i/3)\rfloor$.
Each clock $i+f(n_i)$ in the proof advances by exactly one
period over a lap. The intervals between its readings
therefore count each date once, even if some intervals are
empty. This limits the total reciprocal weight that can be
subtracted at odd sites.

One clock reads nine extra parities beyond the scale set by
the current site on the lower octaves. The possible high
parts of that same integer constrain the frequencies of
the 512 continuations. The estimate allows any permutation
of those continuations.

## What it does not give

A positive excess smaller than the bound remains possible.
The calculation gives neither a bound of $0.01$ nor a test
for nonperiodic escape. Its integer counts use the exact
odd rule, including the added one.

## What was on file and what is new

[[theory/g0_cycles/unit_support/L14485_twenty_odd_primes/_index|L14485]]
checks descent below $2^{40}$ and gives larger period floors.
[[theory/g0_cycles/L15486_collective_margin_from_return_durations/_index|L15486]]
uses return durations to bound the cycle sum below $1/5$.
[[theory/g0_cycles/L15502_cycles_and_escaping_components/_index|L15502]]
bounds even the sum including escaping components below
$0.136923$ in binary units. The four clocks here give an
alternative certificate with a smaller descent range.

## Standing

Proved, tier 0. The card author derived the descent sieve, the
period bounds and the weighted date partitions from the working
note *Periodic Collatz sites below the entropy exponent*, sections
1 to 3. It includes the estimate for all remaining octaves. A
GPT-6.3 Astra reader independent of the source writer and the card
author examined the source argument and the accompanying code. The
reading used the finite calculations as inputs. No independent
verification record or formal proof is filed.

**Dependency roles.** The argument uses no other claim.
The three cited estimates serve only for comparison.

## How to verify

Check the two lifts of each surviving parity word, the
half-open intervals at changes of clock, and the unit
classes modulo three. In the window estimate use inclusion
before centering the rewards. From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L16161_periodic_excess_clock/evidence/main.py
~~~

The [finite checks](evidence/_index.md) cover descent, the
rational bounds and the five contributions to the sum.
Check separately why the strict saving in the last contribution
is uniform over finite families of cycles.

## Roadmap

To reach [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]]
by the same sum one needs an upper bound of zero, or a
lower bound for any surviving cycle exceeding the total.
