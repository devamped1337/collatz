---
name: theory/models_computation/tao_power_rate/L15342_ties_between_shortest_sources
desc: |
  The least slope permitting two shortest odd sources at
  depth n approaches three halves from above at order 1/n.
  A construction follows two negative cycles before joining the
  positive paths. The least slope for three shortest sources
  eventually has a residue formula on units and is constant
  on all odd sources.
tags: []
sources: []
id: L15342
statement: |
  Use the shortcut T(2v)=v, T(2v+1)=3v+2, odd return S and
  duration H_n. At a positive target y prime to six use either
  all positive odd sources or only units prime to six. Let m_d
  minimize H_d at S^d x=y with earlier visits allowed. For n>=1
  put R=max_{1<=i<=n}(m_n-m_(n-i))/i. A tie means at least
  two distinct sources attain m_n. Always R>3/2 at a tie.
  For either domain the minimum tie slope r_n over y exists
  for every n>=22 and is 3/2+Theta(1/n) as n tends to infinity,
  with liminf n(r_n-3/2)>=3/4. At every sufficiently large n
  infinitely many targets have precisely two shortest sources
  w,w+4, both units, simultaneously in both domains, with every
  suffix of w shortest and R=3/2+1/(4k+2) for some k of order n.
  Below log_2(3) the first tie is at 22. The minima at depths
  22 to 50 are tabulated. For R<=25/16 at most two sources are shortest.
  They differ by four if R<31/20, or by at most eight if R<39/25.
  Below log_2(3) the first triple occurs at 65 on units and 67
  on all odds. In the respective domains exactly three occur
  at R=84/53 for infinitely many targets at each depth from then on.
  Let t_n be the minimum R with at least three shortest sources.
  On units, for n>=394, t_n=25/16+1/(16j) with j the largest
  integer congruent to 7 mod 16 at most n-195. On all odds
  t_n>=261/167 with equality exactly at depths n>=522.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-26T02:57:51Z
updated: 2026-12-26T05:02:01Z
---

# theory/models_computation/tao_power_rate/L15342_ties_between_shortest_sources

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15342_ties_between_shortest_sources/_proof|_proof]]: A near tie forces two long prescribed prefixes. A comparison at
the last deficient count and a controlled pair of paths give
ties at prescribed depths. Scaled integers and a second last
violation argument certify the small-depth bounds and triples.

[[theory/models_computation/tao_power_rate/L15342_ties_between_shortest_sources/evidence/_index|evidence/]]: Use exact scaled-coordinate lifts to exclude earlier pairs and
triples. Check positive examples by small intervals and verify
every required closing word directly on integer starts.

***

**The infimum of the slopes permitting a tie for shortest
duration is $3/2$. No finite tie attains it. Its distance from
the minimum at prescribed depth $n$ has order $1/n$.
For three shortest sources the two domains have different
limiting thresholds.**

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$ and on positive odd inputs
$g(x)=v_2(3x+1)$, $Sx=(3x+1)/2^{g(x)}$. Put
$H_i(x)=\sum_{j<i}g(S^jx)$. For a positive target $y$ prime
to six, let $m_d$ be the minimum of $H_d(x)$ over $S^d x=y$.
Earlier visits are allowed, and $m_0=0$. Use all positive odd
starts throughout or just units, the positive integers prime
to six. At depth $n\ge1$ define
$$
 R=\max_{1\le i\le n}(m_n-m_{n-i})/i,\qquad \theta=\log_2 3.
$$
A tie means that two or more distinct sources attain $m_n$.
Let $r_n$ be the minimum of $R$ over all targets with a tie
when this set is nonempty. Use $t_n$ for the minimum when
at least three distinct sources must attain $m_n$.

1. Every tie has $R>3/2$. In both domains $r_n$ exists for
   every $n\ge22$, and
   $$
    3/4\le\liminf_{n\to\infty} n(r_n-3/2)
       \le\limsup_{n\to\infty} n(r_n-3/2)<\infty .
   $$
   For each sufficiently large $n$ there are infinitely many
   targets with exactly two shortest sources $w,w+4$, both
   units, simultaneously in both domains. Every suffix of the
   path from $w$ is shortest for its own depth. The slope is
   $3/2+1/(4k+2)$ for an integer $k$ of order $n$.
2. There are at most two shortest sources for $R\le25/16$.
   In a tie their distance is at most eight for $R<39/25$,
   and exactly four for $R<31/20$.
3. No tie with $R<\theta$ occurs through depth 21. The table
   gives $r_n$ at **every** depth in each range in either
   domain. Each row is realized by infinitely many targets.
4. For $R<\theta$ the first depth admitting at least three
   shortest sources is 65 for units and 67 for all odds.
   In the respective domains each depth from then on admits
   infinitely many targets with exactly three shortest sources
   $x,x+4,x+12$ and $R=84/53$.
5. On units, let $j$ be the largest integer congruent to seven
   modulo 16 at most $n-195$. Then
   $$
    t_n=25/16+1/(16j)\qquad(n\ge394).
   $$
   In particular $n(t_n-25/16)\to1/16$. On all odds,
   $t_n\ge261/167$ whenever defined, with equality exactly
   at the depths $n\ge522$. In both formulas infinitely many
   targets attain the stated minimum with just three shortest
   sources, all units.

| Depths | Minimum slope | Depths | Minimum slope |
|---|---|---|---|
| 22 to 23 | $30/19$ | 35 to 37 | $23/15$ |
| 24 | $11/7$ | 38 | $49/32$ |
| 25 | $25/16$ | 39 to 40 | $55/36$ |
| 26 | $39/25$ | 41 to 43 | $29/19$ |
| 27 to 28 | $14/9$ | 44 to 46 | $32/21$ |
| 29 to 30 | $31/20$ | 47 to 48 | $35/23$ |
| 31 | $17/11$ | 49 | $38/25$ |
| 32 | $37/24$ | 50 | $41/27$ |
| 33 to 34 | $20/13$ | | |

## What it says

The two competing paths are forced to begin like the cycles
through $-5$ and $-1$ as the slope decreases to $3/2$. The
proof builds a common continuation in which no other inverse
path can shorten even a suffix of the smaller start. It also
gives a finite test for a proposed shortest duration and slope
bound. That test uses only $O(n^2)$ candidate starts at slope
at most $\theta$.

The all-odd minimum for triples exceeds the limit on units
by $1/2672$. Allowing odd multiples of three changes the
available **suffixes**, even when all three winning starts
are units.

## What it does not give

For pairs the leading constant remains open. The
number of shortest sources is different from the number
minimizing normalized cost, which is always one. The constructed
targets may vary with depth. A family of such examples gives
no escaping component or positive nontrivial cycle.

## What was on file and what is new

[[theory/g2_divergence/L14396_odd_excess_on_slowly_growing_paths/_index|L14396]] compares inverse paths using local spread
and sums of multipliers. Its first example gives the depth-22
pair here after one odd return. [[theory/models_computation/tao_power_rate/L13848_strict_arrivals_at_a_prescribed_duration/_index|L13848]] concerns
worst-target minimum duration. [[theory/models_computation/tao_power_rate/L14166_duration_of_an_optimal_inverse_path/_index|L14166]] concerns the
cost minimizer. [[theory/models_computation/tao_power_rate/L14216_bounded_marks_with_a_shared_left_site/_index|L14216]] and [[theory/models_computation/tao_power_rate/L14439_unanimous_changes_at_two_fixed_indices/_index|L14439]] also
use translations of negative cycles, and [[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
studies a pair with affine initial data. The issue here is
to **force** a counted meeting while excluding shorter paths
at every suffix. [[theory/models_computation/tao_power_rate/L15341_shortest_paths_and_normalized_cost/_index|L15341]] studies when the two
different optimizations agree. Its slope on shortest paths
is the $R$ used here.

**The search behind "new".** The 2026-12-26 comparison covered
the ledger, theory, research and library pages and pending work
on inverse minima, shortest sources, coalescence, negative
cycles, odd excess, parity coding and the thresholds above.
The comparison is with the corpus. No outside priority is claimed.

## Standing

Recorded at tier 0. Working notes supplied the $3/2$ exclusion,
the strict $31/20$ test and the first tie under that test.
Separate Astra arguments supplied the longer table, paired
construction, triple examples and exact triple thresholds.
The card's author derived
the estimates, checked the inverse comparison and rebuilt
the finite calculations, including the closing words at count
difference six, the periodic graph and direct checks of
both sharp triple constructions. Other Astra readers examined the construction and
the finite reductions independently of the writers and the
card author. No independent verification
record is filed.

**Dependency roles.** The [[theory/models_computation/tao_power_rate/L15342_ties_between_shortest_sources/_proof|proof]] is self-contained.
The linked claims serve for comparison.

## How to verify

Check Section 1 for the necessary prefixes, Sections 2 to 6
for the all-depth construction and Sections 7 to 9 for the
finite bounds and examples. In Sections 10 to 12 check the mark
translations, the closing piece after repeated words and the
change of width at the last possible delay. The
[[theory/models_computation/tao_power_rate/L15342_ties_between_shortest_sources/evidence/_index|exact checks]]
test every required closing state by forward iteration, search
the finite rows for earlier contacts and certify both domains
of witnesses. The full mode is needed for the triple graph.

## Roadmap

To determine the leading constant one needs the least possible
number of additional odd departures on the path starting four
higher. For a single component the separate question is how
often a tie can recur on different levels of that component.
