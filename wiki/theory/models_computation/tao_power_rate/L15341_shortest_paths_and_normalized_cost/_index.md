---
name: theory/models_computation/tao_power_rate/L15341_shortest_paths_and_normalized_cost
desc: |
  Two tests on a table of inverse durations make the unique
  shortest path minimize normalized cost. The first failing depths
  at two endpoints are 29 and 36. The cost winner stays shortest
  at slope three halves in its own duration table. An exact
  three-return loss test is sharp at slope sixteen elevenths.
tags: []
sources: []
id: L15341
statement: |
  Use T(2x)=x, T(2x+1)=3x+2, odd return S, duration H_n.
  Fix a positive unit target y prime to six. Use all positive
  odd starts or just units, allowing earlier visits. At S^d x=y
  let m_d be minimum duration and h_d the duration of the unique
  minimizer of x/2^H_d(x). For u=m,h and n>=1 put
  R_u=max_{1<=i<=n}(u_n-u_(n-i))/i. Each test below implies
  a unique shortest source at n and the same cost minimizer,
  even over all positive odds if tested on units.
  (1) R_m<10/7, or R_m<=10/7 with n<=28 or m_n-n<=11.
  (2) Require m_n-m_(n-7)<=9 when n>=7. Take R_m<23/16, or
  R_m<=23/16 with n<=35 or m_n-n<=14.
  (3) R_h<3/2.
  At equality in (1),(2), with the seventh condition in (2),
  a unique shortest source loses on cost for infinitely many
  targets at each depth from 29,36 respectively with excess
  12,15. Equality in (3) permits two shortest at every depth
  from 35. At R_h<=3/2 the cost winner w is still shortest
  over all odds and the only possible other shortest is w+2.
  If R_m<=16/11, the shortest v is unique and any
  cost loss has winner 4v-1, except 16v-3 for unit starts
  when v=1 mod 3. A three-return comparison decides it.
  This last slope bound is sharp in both domains.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-26T02:28:46Z
updated: 2026-12-26T05:02:01Z
---

# theory/models_computation/tao_power_rate/L15341_shortest_paths_and_normalized_cost

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15341_shortest_paths_and_normalized_cost/_proof|_proof]]: Dyadic differences, the first nonnegative rival label, exact
finite row comparisons, a five-row phase test and families
obtained by appending gap one.

[[theory/models_computation/tao_power_rate/L15341_shortest_paths_and_normalized_cost/evidence/_index|evidence/]]: Exact checks of the finite rows and repeats, inverse witnesses,
negative branch cutoffs and all suffix costs of the phase example.

***

**Shortest duration and least normalized cost select the same
unique source under either of two different slope tests.**

## Statement

Use positive integers, $T(2x)=x$, $T(2x+1)=3x+2$ and the odd
return $Sx=(3x+1)/2^{g(x)}$, $g(x)=v_2(3x+1)$. Write $H_d(x)$
for the sum of the first $d$ gaps $g$. Fix $y$ prime to six.
Use either all positive odd sources or just units, the positive
integers prime to six. At $S^d x=y$, including earlier visits,
put
$$
 m_d=\min H_d(x),\qquad w(d)=\arg\min_x x2^{-H_d(x)},
 \qquad h_d=H_d(w(d)).
$$
Both minima exist, the second is unique and $m_0=h_0=0$.
For $n\ge1$ and $u=m,h$ define
$$
 R_u=\max_{1\le i\le n}\frac{u_n-u_{n-i}}i,\qquad E=m_n-n.
$$

Each of the following conditions makes $w(n)$ the **unique**
shortest source. When tested on units, it also makes this
same unit the unique winner of both comparisons over all odds.

1. $R_m<10/7$. At $R_m=10/7$ it suffices that $n\le28$ or
   $E\le11$.
2. If $n\ge7$ require $m_n-m_{n-7}\le9$. Then $R_m<23/16$
   suffices. At $R_m=23/16$ it suffices that $n\le35$ or
   $E\le14$.
3. $R_h<3/2$.

For either source convention, at equality in the first two
slope tests the unique shortest source can lose on cost.
This occurs for infinitely many targets at each $n\ge29$ with
$E=12$ in (1), and at each $n\ge36$ with $E=15$ and the
seventh condition in (2). At $R_h=3/2$ two shortest sources
occur for infinitely many targets at each $n\ge35$.

More precisely, when $R_h\le3/2$ the cost winner $w=w(n)$
in the tested domain wins on cost and is shortest over all
odds. The only possible additional shortest odd source is
$w+2$. It ties exactly when
$$
 g(w)=1,\qquad w(n-1)=Sw,\qquad m_{n-1}^{\rm unit}=h_n-2,
$$
where the minimum in this last condition always uses units.
For a tie in the unit test require also $3\nmid w+2$.

There is also an **exact loss test** for $R_m\le16/11$. The
shortest source $v$ is unique. It loses on cost exactly when
$n\ge4$, $v\equiv-1\pmod{32}$ and $z=(27v-1)/4$ satisfies
$$
 S^{n-3}z=y,\qquad H_{n-3}(z)=m_n-2.
$$
In this case $w(n)=4v-1$ except that for unit sources and
$v\equiv1\bmod3$ it is $16v-3$. Use the chosen convention
for this last conclusion. In the event of a loss the set of
all cheaper sources consists of all admissible $w$ with
$S^3w=z$. The bound $16/11$ is sharp. In both domains the
test misses a loss at $n=43+11t$ with
$$
 R_m=\frac{16L+1}{11L},\qquad L=24+11t,\qquad t=0,1,2,\ldots .
$$

## What it says

A table of shortest durations can certify the best cost without
searching unbounded durations. The seventh comparison can be
worth more than a uniform cut on every slope. A table of the
durations *of the cost winners* gives a different test with
an exact tie criterion at its boundary. Its entries need not increase.

## What it does not give

The third example shows loss of uniqueness. Its cheaper
source is still shortest. The criterion for an extra odd
source does not assert that this source is prime to three.
Coincidence at the tested depth does not compare the two
cost tables at earlier depths.
Targets in the examples vary with depth. These families do not
supply a single infinite orbit satisfying prescribed tests.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13848_strict_arrivals_at_a_prescribed_duration/_index|L13848]] bounds worst-target minimum duration
asymptotically. [[theory/models_computation/tao_power_rate/L14166_duration_of_an_optimal_inverse_path/_index|L14166]] bounds the duration of the
unit cost winner. [[theory/models_computation/tao_power_rate/L15101_direct_steps_of_minimizing_paths/_index|L15101]] optimizes a related
fixed-duration problem with a cap on odd steps.
[[theory/g2_divergence/L14396_odd_excess_on_slowly_growing_paths/_index|L14396]] gives a comparison under spread and sum
hypotheses on a prescribed path. Here the input is a sequence
of optimal durations to one terminal. The two endpoint depths,
the single-rival rule and the test using $h$ concern the
interaction of the two optimizations.

**The search behind "new".** On 2026-12-26 the ledger, theory,
research and library pages and pending changes were checked
for inverse duration, shortest paths, adjacent maxima, normalized
cost, odd excess, the odd lift and the displayed cutoffs. This
is a comparison with the corpus. No outside priority is claimed.

## Standing

Recorded at tier 0. Working notes supplied the strict $10/7$
comparison, endpoint example and depth extension. Further Astra
work checked that comparison and produced the seventh condition,
the rival rule, its sharpness family and the test using $h$.
The card's author rederived the bounds and lift arguments,
simplified the entry calculation and implemented the checks
separately from the working programs.
The state reductions and endpoint witnesses have been examined
separately. No independent verification record is filed.

**Dependency roles.** The proof supplies its own inverse
estimates. The claims in the comparison above are context.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15341_shortest_paths_and_normalized_cost/_proof|proof]] check the grid and two exceptions,
the negative input used to enter the integer calculation, and
the exact row repetitions in Sections 5 and 9. The
[[theory/models_computation/tao_power_rate/L15341_shortest_paths_and_normalized_cost/evidence/_index|finite certificates]]
also exhaust the witness trees, including an independent check
of normalized costs at all suffix depths.

## Roadmap

On an escaping component the two slopes correspond to different
sequences of labels. The finite test can be applied at a common
later meeting once the needed label maxima are attained there.
Passing to all levels requires a separate argument about the
frequency of suitable records.
