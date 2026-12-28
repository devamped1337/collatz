---
name: theory/g1_tower/L16063_periodic_pieces_at_odd_density_one
desc: |
  On a fixed rational orbit of either sign with odd density one,
  unless it reaches the all-odd fixed point, a late window needs
  logarithmically many periodic pieces in terms of its even count.
  The periods and fractions of ones may vary between pieces.
tags: []
sources: []
id: L16063
statement: |
  Use binary logs. Fix an odd integer c and a rational x with odd
  denominator. From x take x_t under the shortcut x/2 at even
  numerator and (3x+c)/2 at odd numerator in lowest terms,
  starting at t=0. Let e(t) count even departures before t.
  Suppose x_t never equals -c and e(t)=o(t). For integers m,P>=1
  put R(m)=min(m^(1/3),m/(1+e(6m))). Let k(m,P) be the minimum
  number of internal cuts partitioning the departure word on
  m<=t<6m into nonempty consecutive pieces, each matching a
  periodic word of period at most P, independently for each piece.
  Then R(m) tends to infinity and for every choice 1<=P_m<=sqrt(m)
  of integer caps, liminf_(m to infinity) k(m,P_m)/log R(m)
  is at least 1/log 100.
  Consequently if the word after any finite prefix is the
  concatenation of 1^a_j 0^d for j>=1, with d>=1 fixed and
  positive integer lengths a_j tending to infinity and eventually
  nondecreasing, then liminf_(J to infinity) a_J/(log J log log J)
  is at least 1/(log 100 log 6). No such rational x realizes
  the tail with d=1 and a_j=2 floor(log j)+(j mod 2), j>=1,
  even without monotonicity. [map: shortcut with odd offset]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g1_tower/L16063_periodic_pieces_at_odd_density_one

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L16063_periodic_pieces_at_odd_density_one/_proof|_proof]]: Subtract the fixed point at each phase and weight by the even
count and the fixed denominator. A grid places changes early
in each shift. Divisibility propagates equal sums to late
dates where the digits can be recovered.

[[theory/g1_tower/L16063_periodic_pieces_at_odd_density_one/evidence/_index|evidence/]]: Check the weighted recurrence on signed rational paths,
the cut positions on integer and noninteger grids, and
digit recovery at unequal spacings.

***

**If a rational shortcut orbit avoids the all-odd fixed point
and its even departures have density zero, no bounded number of
short periods can describe its late windows.**

## Statement

Use binary logarithms. Fix an odd integer $c$ and a rational
$x$ of odd denominator, of either sign. Start at $x_0=x$ and
use $x/2$ for even numerator and $(3x+c)/2$ for odd numerator
in lowest terms. Let $e(t)$ count even departures before $t$.
Suppose $x_t\ne-c$ at every date and $e(t)=o(t)$.

For integers $m,P\ge1$ put
$$
              R(m)=\min\left(m^{1/3},\frac{m}{1+e(6m)}\right).
$$
Let $k(m,P)$ be the minimum number of internal cuts needed
to partition the departure word on $m\le t<6m$ into nonempty
consecutive pieces. Each must agree with a periodic word of
period at most $P$, with word and phase chosen independently
for each piece. Then $R(m)\to\infty$ and for any sequence of
integer caps $1\le P_m\le\sqrt m$,
$$
       \liminf_{m\to\infty}\frac{k(m,P_m)}{\log R(m)}
                           \ge\frac1{\log 100}.                \tag{1}
$$

If after a finite prefix the departure word is
$1^{a_1}0^d\,1^{a_2}0^d\cdots$ with fixed integer $d\ge1$
and positive integer $a_j$ eventually nondecreasing and tending
to infinity, then
$$
       \liminf_{J\to\infty}\frac{a_J}{(\log J)\log\log J}
                           \ge\frac1{(\log 100)(\log 6)}.       \tag{2}
$$
There is also no rational realization of the nonmonotone tail
$d=1$, $a_j=2\lfloor\log j\rfloor+(j\bmod 2)$, $j\ge1$.

## What it says

The words on successive pieces can have different fractions
of ones. A piece can end in the middle of a period. In the
example at the end of the statement the run length changes
at every block, yet very few periodic pieces describe the window.

## What it does not give

The initial rational is fixed throughout (1). The result
neither excludes all orbits of odd density one nor bounds
the number of pieces with unrestricted periods.

## What was on file and what is new

The comparison covered the claim ledger for periodic pieces,
odd density one, and changes of run length.
[[theory/g1_tower/L14387_local_changes_in_odd_run_length/_index|L14387]]
gives this rate for changes of eventually nondecreasing odd
run lengths with fixed gaps on positive integer orbits.
Its grid argument extends here to arbitrary periodic pieces
on signed rationals. The count is minimized over all cuts.
[[theory/g2_divergence/L13809_interruptions_of_periodic_parity/_index|L13809]]
allows interruptions for positive integers and requires a common
odd fraction.
[[theory/g2_divergence/L15472_height_after_a_compressed_prefix/_index|L15472]]
treats compressed words under the finite-place Subspace Theorem.
The present estimate uses elementary divisibility and counting.
The example also admits a direct exclusion by the long repeated
factors in
[[theory/g2_divergence/L15202_low_complexity_words_are_not_rational_itineraries/_index|L15202(a)]].
It illustrates (1).

The library records
[[../library/lopez_stoll_2021_divergent_rational_orbits/theorem_1|the disputed argument for Theorem 1 of López and Stoll]].
Its claimed odd-density conclusion would exclude the orbits
under consideration altogether. No such conclusion is assumed.

## Standing

The generalization comes from a project working argument on
periodic pieces. The card author (GPT-6) read that argument
and the proof of L14387 and derived the estimates here for
signed rationals, including the denominator factor, the recovery
of the digits, and both run applications. This is an author record.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** L14387 supplies the method. The proof
below establishes every estimate it uses, including those for
the grid and disjoint windows. No other claim is a premise.

## How to verify

In [the proof](_proof.md) check why the states escape in absolute
value, how a single multiplier works even when the period changes,
and how the cut locations determine the only possible error
dates in a sampling interval. The two counting inequalities use
opposite ends of that interval of shifts.
[The finite checks](evidence/_index.md) test the recurrence,
grid rounding, and digit recovery.

## Roadmap

The stated estimates are closed. They leave open the
[[research/kills_and_linear_floor/common_wall|pure tower problem]]
when many pieces are needed or the periods are too long.
