---
name: theory/g0_cycles/L16163_period_and_odd_range
desc: |
  The least site on an extra cycle is below the sixteenth
  power of its odd count p, and below p^4 for p<2^512.
  The largest odd site exceeds the least by a factor
  greater than 2^(109/100).
tags: []
sources: []
id: L16163
statement: |
  Use T(2v)=v and T(2v+1)=3v+2 on positive integers.
  On any cycle other than {1,2} let p count the odd sites
  in one least period. Write m and B for the least and
  greatest odd sites respectively. Then m<p^16 and
  log_2(B/m)>109/100. If p<2^512 then also m<p^4.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L16161]
created: 2026-12-27T10:47:04Z
updated: 2026-12-27T10:55:41Z
---

# theory/g0_cycles/L16163_period_and_odd_range

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L16163_period_and_odd_range/_proof|_proof]]: Use rational approximants and a logarithmic integral to bound
the least odd site in terms of the odd count. A restricted range
then permits too few binary words to distinguish all odd sites.

[[theory/g0_cycles/L16163_period_and_odd_range/evidence/_index|evidence/]]: Check short rational approximants, the denominator estimate,
interval products and both ranges of the itinerary count.

***

**The ratio of the greatest to the least odd site on an
extra cycle exceeds $2^{109/100}$.** The proof bounds the
height of the minimum and counts how many distinct gap
strings fit inside a narrow interval of logarithmic heights.

## Statement

Use $T(2v)=v$ and $T(2v+1)=3v+2$ on positive integers.
For each cycle other than $\{1,2\}$ let $p$ be its number
of odd sites in one least period, and let $m,B$ be its
least and greatest odd sites respectively. Then
$$
 m<p^{16},\qquad \log_2(B/m)>109/100 .
$$
For $p<2^{512}$ one also has $m<p^4$.

## What it says

The difference between the least period and $p\log_2 3$
is smaller than $p/m$. For $p<2^{512}$ a finite table of
rational approximants bounds the same difference from below.
For larger $p$ two signed integrals on $[2,3]$ and $[3,4]$
give the lower bound after clearing denominators.

A gap is the number of steps between successive odd sites.
If $\log_2(B/m)\le1.09$, each starting phase leaves at most
five positions in every group of 53 where the cumulative
gap can take two values. Counting the possible phases and
these binary choices gives fewer than $p$ gap strings by
the time each string determines its starting site.

## What it does not give

The fourth power bound stops short of $p=2^{512}$. The
range estimate concerns odd sites and does not bound the
absolute height of the cycle independently of its period.

## What was on file and what is new

[[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505(a,b)]]
gives $B/m>5/2$ and $m<(2^{53}/3)p^{31/6}$ with published
prime and continued fraction estimates.
[[theory/g0_cycles/L13714_full_window_all_alphabet_spread_and_binary_sixfold_eightfold_exclusions/_index|L13714(b1)]]
also gives $m<2^{21}p^2$ in the shorter range.
The alternative proof here derives the needed bound on the
least common multiple by factorial ratios and uses direct
approximation checks and the count in groups of 53.

## Standing

Proved, tier 0. The card author developed in the
[proof](_proof.md) the height and range arguments of the working
note *Periodic Collatz sites below the entropy exponent*, sections
6 and 7. A GPT-6.3 Astra reader independent of the source writer
and the card author examined the source argument and the
accompanying code. The reading used the finite calculations as
inputs. No independent verification record or formal proof is
filed.

**Dependency roles.**
[[theory/g0_cycles/L16161_periodic_excess_clock/_index|L16161]]
gives $m>3\cdot2^{33}$, $p\ge190537$, the period slope
bounds and the formula for the excess. Its parity bijection
converts enough gaps into a unique starting site in the
stated height interval.

## How to verify

For each approximant check that its denominator exceeds
$p$ on its entire octave. In the integral estimate check
divisibility at all three endpoints and retain the factor
$p$ in the lower bound. From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L16163_period_and_odd_range/evidence/main.py
~~~

The [finite checks](evidence/_index.md) cover 495 indices
from 17 through 511, the initial least common multiples
through 4096, the 200 intervals for the integrand bound,
and both derivative estimates for the string count.

## Roadmap

A wider strip permits more binary choices. Improving the
range by this method calls for constraints on which choices
can occur together. A lower bound on the range alone leaves
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]]
open.
