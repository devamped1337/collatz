---
name: theory/g0_cycles/L16080_octave_visits_and_the_full_ascent
desc: |
  In an odd cycle, subtract the cost of climbing from the
  minimum to the maximum from the time outside any octave.
  The remainder dominates both log K and K divided by the
  log of the maximum. The bound uses the Subspace Theorem
  and gives no effective threshold.
tags: []
sources:
  - "Pietro Corvaja and Umberto Zannier, On the length of the continued fraction for values of quotients of power sums, Journal de théorie des nombres de Bordeaux 17 (2005), 737–748, p. 741, finite-place rational Subspace Theorem."
id: L16080
statement: |
  Assume the finite-place rational Subspace Theorem and the bound
  of L14700(a) on its stated inputs. Use S(x)=(3x+1)/2^v2(3x+1)
  on positive odd integers. On cycles of least period K tending to
  infinity put m=min x, X=max x, H=log X, W=log(X/m), p=log(3/2)
  with binary logs. For real Y>0 let D count sites of a lap outside
  [Y,2Y]. Uniformly in Y, (pD-W)/(K/H+log K) tends to infinity.
  Also put t=log_3 Y. For t tending to infinity with t=o(K) and
  fixed 0<eta<=1 set beta=eta/1000. The number of starts of
  ceil(eta t) consecutive sites in [Y,2Y] is at most
  (20/beta) times the number of sites <=Y^(1-beta/2), plus o(K).
  If D=o(K), necessarily t tends to infinity, t=o(K), and the
  number B of cyclic excursions outside the octave satisfies
  B t/K tending to infinity. [map: odd Syracuse]
status: proved
tier: 0
depends_on: [L14700, L15818, L15819]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g0_cycles/L16080_octave_visits_and_the_full_ascent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L16080_octave_visits_and_the_full_ascent/_proof|_proof]]: Compare windows on disjoint intervals where the octave
determines their steps. Count the low returns between
components. Split the climb at the two ends of the octave
and bound the growth of a fixed number of runs.

[[theory/g0_cycles/L16080_octave_visits_and_the_full_ascent/evidence/_index|evidence/]]: Test complete-window counts on short cyclic strings
and the two ascent charges on actual positive odd paths.

***

**Even after paying for the full climb from the least to the
greatest odd site, a long cycle must spend extra time outside
every octave.**

## Statement

Use the map $S(x)=(3x+1)/2^{v_2(3x+1)}$ on positive odd integers,
where $v_2$ is the exponent of two. Take cycles of least period
$K\to\infty$. All counts are over one lap with cyclic continuation.
Write $\log=\log_2$ and set
$$
 m=\min x_i,\quad X=\max x_i,\quad H=\log X,\quad
 W=\log(X/m),\quad p=\log(3/2).
$$
Use L14700(a) on its stated inputs and assume the finite-place
rational Subspace Theorem. For real $Y>0$ let $D$ count sites
outside $[Y,2Y]$. Uniformly over these choices,
$$
                   \frac{pD-W}{K/H+\log K}\longrightarrow\infty .       \tag{1}
$$

For $t=\log_3 Y\to\infty$ with $t=o(K)$ fix $0<\eta\le1$ and set
$\beta=\eta/1000$. Let $P_\eta$ count starts whose next
$\lceil\eta t\rceil$ sites, including the start, are in $[Y,2Y]$.
Then
$$
      P_\eta\le \frac{20}{\beta}\#\{i:x_i\le Y^{1-\beta/2}\}+o(K).       \tag{2}
$$
If $D=o(K)$, these conditions on $t$ hold automatically. With $B$
the number of maximal cyclic runs outside the interval, we have
$Bt/K\to\infty$.

## What it says

Many long stays require many visits below a smaller power of
the lower endpoint. When almost all sites are in one octave,
even the number of separate excursions has to grow faster than
$K/\log Y$. The subtraction in (1) uses both sides of the octave
and accounts for a peak arbitrarily far above it.

## What it does not give

There is no effective onset. These bounds allow frequent short
excursions. They give neither a polynomial bound on $X$ in terms
of $K$ nor an exclusion of nontrivial cycles.

## What was on file and what is new

[[theory/g0_cycles/L14412_odd_cycle_sites_outside_a_widened_octave/_index|L14412]]
bounds the number outside even a slightly widened octave relative
to $\sqrt K$ on its inputs. Here the ratio is exactly two and the
cost of the ascent is subtracted.
[[theory/g0_cycles/L15438_odd_cycle_visits_above_three/_index|L15438]]
and [[theory/g0_cycles/L15439_odd_cycle_stays_up_to_four/_index|L15439]]
treat stays above a fixed minimum and below various larger multiples
of it. Here the octave can move arbitrarily high.

**Scope of the comparison.** The ledger and cycle cards were
checked for octaves, visits, stays, and spread. These are comparisons
to the named results. No outside priority claim is made.

## Standing

Author-recorded at tier 0. The card author (GPT-6) read the
working arguments on long visits and ascent, and derived the proof
here using two comparisons of marked paths. The proofs of the
three inputs are taken as given. The finite checks are author
checks.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** [[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700(a)]]
bounds the minimum and separates rounding thresholds. Its prime
and continued fraction estimates and finite inputs are inherited.
[[theory/g0_cycles/L15818_matching_paths_with_a_choice_of_clock/_index|L15818]]
compares two windows using the odd count as clock.
[[theory/g0_cycles/L15819_separate_references_for_marked_intervals/_index|L15819]]
bounds shortcut time over a fixed number of runs. Both comparisons
use the [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
at infinity, two, and three in fixed dimension. The library records
the statement on p. 741 as checked and imports the theorem.

## How to verify

Check the gap costs in the [proof](_proof.md) with the clock set to
the odd count, the order of the two limits in (2), and which sites
are charged on each ascent. The
[[theory/g0_cycles/L16080_octave_visits_and_the_full_ascent/evidence/_index|finite checks]]
cover path identities and the counting of visits.

## Roadmap

The estimates are complete on the stated inputs. They leave open
how much time can be spent in many short visits.
