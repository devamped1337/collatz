---
name: theory/g1_tower/L15911_smooth_endpoints_at_fixed_lag/evidence
desc: |
  Check the ordered rational terms against shortcut
  trajectories, extract the two sets of rank pivots
  and bracket the search cutoff at lag one.
tags: []
sources: []
created: 2026-12-27T09:59:25Z
updated: 2026-12-27T09:59:25Z
---

# theory/g1_tower/L15911_smooth_endpoints_at_fixed_lag/evidence

[[theory/g1_tower/L15911_smooth_endpoints_at_fixed_lag/_index|..]]

[[theory/g1_tower/L15911_smooth_endpoints_at_fixed_lag/evidence/main.py|main.py]]: ...

***

Run the [program](main.py) from the repository root.
Allow ten seconds for full mode. It uses integers and
exact rational arithmetic.

~~~sh
uv run --no-sync python wiki/theory/g1_tower/L15911_smooth_endpoints_at_fixed_lag/evidence/main.py
uv run --no-sync python wiki/theory/g1_tower/L15911_smooth_endpoints_at_fixed_lag/evidence/main.py --quick
~~~

Count odd and even steps directly from every positive odd
start below 1024 through five runs, or below 128 through
three runs in quick mode. At each lag check (2) and (3)
of the [proof](../_proof.md), including recovery of the
terminal site, the cleared prefix bounds and the sign
of the last prefix. For lags through three enumerate all
subsets to test nonvanishing. Test the valuation identity
in (5) at $3,5,7,11,13$. Include the start $8153$ at
lag two, where omitting the exponent from the denominator
would give one instead of three at the prime three.

At each lag form both sets of generators with odd prime
sets $\varnothing,\{3\},\{5,7\},\{3,5,7\}$. Extract the
valuation differences, undo their powers of three, and
recover the identity matrix. The starts $3,5$ give
different initial run lengths but the same $A=9$ and
the same next start.

Check (d) for $x_0=2^a-1$ through $a=200$.
Evaluate $Y,C$ for $h=1$, $P=\{3\}$ and compare
$C L^2$ with $2^{L-1}$ at all integers from $4$ to
$111$. This tests the cutoff, without searching up
to the resulting height. These computations do not
verify the published inputs or the infinite estimates.
