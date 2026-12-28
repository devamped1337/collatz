---
name: theory/models_computation/tao_power_rate/L15946_switches_at_finite_inverse_minima
desc: |
  At one target, unit winners switch once per three
  inverse depths for as long as prescribed. The target
  can itself return to one in a single odd step.
tags: []
sources: []
id: L15946
statement: |
  On positive odds let g(x)=v_2(3x+1), Sx=(3x+1)/2^g(x),
  H_n(x)=sum_(0<=i<n) g(S^i x). For any integer N>=1
  take positive even t with y=(29+3^(N+1)t)/37 integral.
  At every depth n=3k+r<=N, k>=0, 1<=r<=3, minimize
  x/2^H_n(x) over S^n x=y. For x prime to six take
  (a,b)=(7,1),(25,5),(121,9) in order of r. For all odd
  x take (7,1),(-3,3),(21,7). The unique winner in each
  domain has h=H_n(x)=6k+b and x=(a+2^h 3^(N+1-n)t)/37.
  Reading unit winners from depth 3k+4 down to 3k+1
  whenever 3k+4<=N gives duration differences -2,4,4
  and only the last two transitions are S steps.
  One can have log_2 y=N log_2 3+O(1), or alternatively
  choose arbitrarily large y with Sy=1.
  [map: odd return S]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T07:43:02Z
updated: 2026-12-27T07:43:02Z
---

# theory/models_computation/tao_power_rate/L15946_switches_at_finite_inverse_minima

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15946_switches_at_finite_inverse_minima/_proof|_proof]]: Transfer the full competition to a signed rule ending
at 29. A three-level comparison there excludes every
source outside a graph of eight sites.

[[theory/models_computation/tao_power_rate/L15946_switches_at_finite_inverse_minima/evidence/_index|evidence/]]: Verify the signed core, the finite exclusion below 41,
the external comparisons and both families of lifts.

***

**A finite list of cost minima at a single target can
repeat one switch and two direct steps arbitrarily
many times.**

## Statement

On positive odd integers put
$$
 g(x)=v_2(3x+1),\quad Sx=(3x+1)/2^{g(x)},\quad
 H_n(x)=\sum_{i=0}^{n-1}g(S^i x).
$$
For any integer $N\ge1$ take a positive even integer $t$
such that $y=(29+3^{N+1}t)/37$ is integral. This target
is prime to six. At each depth $1\le n\le N$ minimize
$x/2^{H_n(x)}$ over $S^n x=y$, allowing earlier visits.
Use either sources prime to six (units) or all positive
odd sources.

Write $n=3k+r$ with $1\le r\le3$. Select $(a,b)$ from
the corresponding column.

| Sources | 1 | 2 | 3 |
|---|---|---|---|
| Units | $(7,1)$ | $(25,5)$ | $(121,9)$ |
| All odds | $(7,1)$ | $(-3,3)$ | $(21,7)$ |

In either domain the unique winner is given by
$$
 h=H_n(x)=6k+b,\qquad x=(a+2^h3^{N+1-n}t)/37.
$$
Read unit winners from depth $3k+4$ down to $3k+1$
whenever $3k+4\le N$. The deeper duration minus the
shallower one runs through $-2,4,4$. Exactly the last
two transitions are direct, meaning that $S$ takes the
deeper winner to the shallower one.

One can use $\log_2 y=N\log_2 3+O(1)$. Alternatively
one can choose arbitrarily large targets with $Sy=1$.

## What it says

The three transitions have total duration difference
$s=6$, length $p=3$ and direct count $D=2$. Thus
$22s+26p=105D$, even after concatenating whole triples.
Every possible duration competes at every tested depth.
At two depths per triple a multiple of three improves
strictly on the unit winner.

## What it does not give

The terminal varies with the length budget. This tests
finite comparisons at slope two. It gives no permanent
minimizer or sharpness at the slope of a long cycle.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14189_direct_steps_between_adjacent_minima/_proof|L14189, (8)]]
bounds $22s+26p-105D$ above up to a bounded error for
permanent minima. The finite examples attain zero for
the same expression, outside that permanent setting.
The search on inverse costs and direct returns also found
[[theory/models_computation/tao_power_rate/L15341_shortest_paths_and_normalized_cost/_index|L15341]]
on shortest sources versus cost winners and
[[theory/models_computation/tao_power_rate/L15344_label_records_and_direct_returns/_index|L15344]]
on direct frequencies and label records. Here both lists
of winners are explicit at every depth to the same target.

## Standing

Proved at tier 0, recorded by Plasma AI. The signed
construction and comparison come from a research note
on adjacent minima. A separate GPT-6 Astra reader of
the source checked the small graph and flagged the
need for a first exit argument on negative sites.
The GPT-6 card author reconstructed the lift, phase
comparisons and target choices, including that repair.
The source reading does not verify this version.

**Dependency roles.** The cited results are comparisons.
The proof uses elementary arithmetic only.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15946_switches_at_finite_inverse_minima/_proof|proof]]
check how the cost changes at the first entry into the
finite graph. The [[theory/models_computation/tao_power_rate/L15946_switches_at_finite_inverse_minima/evidence/_index|checks]]
include all eighteen short comparisons and sample lifts.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15946_switches_at_finite_inverse_minima/evidence/main.py
~~~

## Roadmap

The finite construction is proved. Whether switches
persist under unbounded extensions at a fixed target
requires a different argument.
