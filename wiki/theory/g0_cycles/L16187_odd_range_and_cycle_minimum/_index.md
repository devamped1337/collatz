---
name: theory/g0_cycles/L16187_odd_range_and_cycle_minimum
desc: |
  The minimum m of an extra cycle with p odd sites is
  below p^(111/20), and below p^3 for p<2^4096. The odd
  sites span more than 1.28 bits of logarithmic height.
  The proof averages over 665 consecutive starting sites.
tags: []
sources: []
id: L16187
statement: |
  Use T(2v)=v and T(2v+1)=3v+2 on positive integers.
  For any cycle except {1,2} let p count its odd sites
  in one least period. Let m and B be the least and
  greatest odd sites respectively. Then m<p^(111/20)
  and log_2(B/m)>1.28. For p<2^4096 also m<p^3.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L16185]
created: 2026-12-27T11:50:31Z
updated: 2026-12-27T11:55:10Z
---

# theory/g0_cycles/L16187_odd_range_and_cycle_minimum

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L16187_odd_range_and_cycle_minimum/_proof|_proof]]: A signed integral and a phase count bound the minimum and odd oscillation.

[[theory/g0_cycles/L16187_odd_range_and_cycle_minimum/evidence/_index|evidence/]]: Check the integral bounds, short rational approximations
and both ranges in the odd-site strip estimate.

***

**The greatest odd site of an extra cycle exceeds
$2^{1.28}$ times its least odd site.** The proof first
bounds the minimum in terms of the odd count, then counts
gap strings by averaging over cyclic shifts of the lap.

## Statement

Use $T(2v)=v$ and $T(2v+1)=3v+2$ on positive integers.
For any cycle other than $\{1,2\}$ let $p$ count its odd
sites in one least period. Let $m$ and $B$ be its least
and greatest odd sites respectively. Then
$$
 m<p^{111/20},\qquad \log_2(B/m)>1.28 .
$$
If $p<2^{4096}$, then also $m<p^3$.

## What it says

For a lap of length $S$ the positive difference
$S\ln2-p\ln3$ is less than $p/(3m)$. To bound this
difference from below, use rational approximations for
the shorter periods and a symmetric rational integrand
on $[35,40]$ and $[40,42]$ for the longer ones. The two
integrals have opposite signs. Their combination is
positive and the coefficient of the logarithmic
difference is negative. Clearing denominators therefore
gives a positive integer.

A gap counts steps from an odd site to the next odd site.
In a strip of width $1.28$ in binary logarithms, the
cumulative gap at each position has at most two choices
for a given starting height. Among 665 consecutive odd
starting sites at most 187 can have a choice there.
Averaging over the lap gives too few strings to
distinguish all $p$ sites, yet enough parity bits to
recover each starting site uniquely.

## What it does not give

The cubic estimate excludes the endpoint $p=2^{4096}$.
The range uses odd sites alone. Neither bound limits
the odd count independently of the cycle.

## What was on file and what is new

[[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505(a)]]
already gives $B/m>5/2$.
[[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700(a)]]
gives $m<2^{53}p^{98/19}/3$ on its published inputs,
which implies the stated minimum bound for $p\ge2^{4096}$.
For $p<2^{4096}$,
[[theory/g0_cycles/L13714_full_window_all_alphabet_spread_and_binary_sixfold_eightfold_exclusions/_index|L13714(b1)]]
bounds $m$ by $2^{21}$ times the square of the reduced
denominator of $S/p$. That denominator lies between two
and $p$ since $1<S/p<2$. The floor $p\ge10781274$ in
[[theory/g0_cycles/unit_support/L14485_twenty_odd_primes/_index|L14485]]
therefore gives $m<p^3$. The independent proof here uses
the smaller floor $p\ge190537$, derives its own denominator
bounds and averages the optional positions on the actual lap.

## Standing

Proved, tier 0. The [proof](_proof.md) derives the height
and range estimates of the working note *Periodic Collatz
sites from two directions*, section 9. A GPT-6.3 Astra
reader independent of the source and card writers checked
the source argument and traced the code at the stated
finite inputs, including the integral signs and the cyclic
average. That reading did not include a numerical replay
or verification of this rewrite.

**Dependency roles.**
[[theory/g0_cycles/L16185_incoming_cost_of_periodic_sites/_index|L16185]]
gives the unit descent, period floors, logarithm estimates,
odd excess identity and parity bijection. No estimate for
the number of periodic sites is needed.

## How to verify

Check the pole coefficients at the primes dividing 840
and the sign of the simple term after substitution.
Each odd starting site must occur in exactly 665 cyclic
runs. From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L16187_odd_range_and_cycle_minimum/evidence/main.py
~~~

The [finite checks](evidence/_index.md) include the
approximants for bit indices 17 through 4095, the
integral mesh and both derivative tests in the strip
count. The larger exponent applies from index 4096.

## Roadmap

A stronger range estimate by this argument would require
tighter control of the joint choices at different gap
positions or a smaller exponent for the minimum. A range
estimate alone leaves
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]]
open.
