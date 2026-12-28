---
name: theory/models_computation/tao_power_rate/L15465_five_prime_covers_of_odd_predecessors
desc: |
  Five primes can divide every immediate odd predecessor at
  only (3H+43)/16 sites among H shortcut departures, counting
  odd sites prime to three. The primes may change at every
  site. A predecessor escaping the six fixed tests can always
  be chosen within 24 steps at every other odd unit.
tags: []
sources: []
id: L15465
statement: |
  On positive integers take T(2n)=n, T(2n+1)=3n+2. For an
  odd b prime to three its immediate odd predecessors are the
  integers (2^g b-1)/3 for g>=1 for which the quotient is
  integral. Call b covered if a set of at most five primes
  meets the prime divisors of every such predecessor. Allow
  equality with a divisor. Then b is uncovered iff some such
  predecessor with g<=24 is coprime to 2^24-1. In any H>=1
  successive departures under T let C count covered sites,
  with multiplicity and a separate choice of primes per site.
  Then 16C<=3H+43. If a least positive start never reaching
  one exists, among the odd departures of each sufficiently
  long prefix from it, more than seven tenths are uncovered
  odd sites prime to three. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-26T08:23:12Z
updated: 2026-12-26T08:23:12Z
---

# theory/models_computation/tao_power_rate/L15465_five_prime_covers_of_odd_predecessors

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15465_five_prime_covers_of_odd_predecessors/_proof|_proof]]: Irredundant covers reduce to six tests. Two finite
potential inequalities then charge every covered
departure on the residue graph.

[[theory/models_computation/tao_power_rate/L15465_five_prime_covers_of_odd_predecessors/evidence/_index|evidence/]]: Check the covering classes, the two finite potentials,
and the least-start exception bound by integer arithmetic.

***

**An exact test for a cover by five primes gives a frequency
bound along every positive trajectory.**

## Statement

Use $T(2n)=n$, $T(2n+1)=3n+2$ on positive integers. Call
an odd $b$ prime to three an odd unit. Its immediate odd
predecessors are all the positive odd starts whose next odd
site is $b$. They are precisely
$$
             (2^g b-1)/3,\qquad g\ge1,\quad 2^g b\equiv1\pmod3 .
$$
The duration in shortcuts is $g$. An odd unit is **covered**
if some set of at most five primes meets the prime divisors
of every such predecessor. A prime counts as its own divisor.

For an odd unit, failure of this covering property is equivalent
to the existence of a predecessor with $g\le24$ coprime to
$$
             Q=2^{24}-1=9\cdot5\cdot7\cdot13\cdot17\cdot241 .
$$
For every $x\ge1$ and $H\ge1$ count the dates $0\le i<H$ at
which $T^ix$ is a covered odd unit. Their number $C$ satisfies
$$
                         16C\le3H+43 .
$$
The covering primes may change at each date. Repeated visits
count separately.

If $m$ is the least positive integer never reaching one, then
in every sufficiently long prefix from $m$ more than seven
tenths of the odd departures are uncovered odd units.

## What it says

Six fixed prime tests suffice to decide whether *any* five
primes can cover the entire first odd inverse level. Along a
cycle of shortcut period $H$, the number of covered departures
per period is at most $3H/16$, by applying the bound to many
periods. The least-start conclusion also covers orbits that
enter a cycle after some transient.

## What it does not give

The short predecessor can have a large prime factor and still
be composite. Even an uncovered site could have a cover by
more primes. The frequency bound concerns dates along an orbit.
It gives no bound on the smallest member of the component.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14550_first_odd_mergers_of_neighbors/_index|L14550]]
records immediate odd predecessors where two orbits meet.
Here the test concerns divisibility on *all* incoming branches
at one odd return. The proof also controls successive
occurrences of the covering property.

**The search behind "new".** On 2026-12-26 the ledger,
theory, research, and library Markdown pages were searched
for immediate odd predecessors, prime covers, five-prime
covers, $2^{24}-1$, $16777215$, and $3H+43$. The search found
uses of this period for other covering problems. It found
no such trajectory bound. No outside literature search was
made.

## Standing

Recorded at tier 0. The statement, order argument, and two
finite potential inequalities came from an Astra working text.
A second Astra reader, independent of the writer and the card
author, read the source argument and checked its finite
calculation. The card author also read the whole argument.
The card author derived the classification and path argument
and wrote a new enumeration of covering classes. The
finite inequalities in both potentials are computational
parts of the proof. No independent verification record is filed.

**Dependency roles.** The proof uses no other claim. The
comparison with mergers is for context.

## How to verify

Read the [[theory/models_computation/tao_power_rate/L15465_five_prime_covers_of_odd_predecessors/_proof|proof]]
for the reduction to six tests and the splitting of paths of
arbitrary length. Run the
[[theory/models_computation/tao_power_rate/L15465_five_prime_covers_of_odd_predecessors/evidence/_index|integer certificate]]
for both potentials. In particular, the search must include
paths back to the starting mark and all three preimages of
each admissible odd edge.

## Roadmap

The bound is complete at the stated standing. A conclusion
about actual primality would require control of prime factors
outside the six tests.
