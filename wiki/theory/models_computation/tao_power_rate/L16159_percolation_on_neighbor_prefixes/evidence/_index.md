---
name: theory/models_computation/tao_power_rate/L16159_percolation_on_neighbor_prefixes/evidence
desc: |
  Enumerate connected leaf sets and test three schedules
  against the energy bounds. Check the killed gap and
  stopped likelihood on every word through twelve bits.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16159_percolation_on_neighbor_prefixes/evidence

[[theory/models_computation/tao_power_rate/L16159_percolation_on_neighbor_prefixes/_index|..]]

[[theory/models_computation/tao_power_rate/L16159_percolation_on_neighbor_prefixes/evidence/main.py|main.py]]: ...

***

Run at the repository root with Python and the shared tools.
Allow a few seconds. The program uses integers and rational
arithmetic throughout.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16159_percolation_on_neighbor_prefixes/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16159_percolation_on_neighbor_prefixes/evidence/main.py --quick
~~~

## Prefixes

For $n=12$ (quick mode 8), iterate the actual neighbors
$x,x+1$ for every $2^n\le x<2^{n+1}$. Check that the
absolute odd-count gap agrees across lifts of each prefix.
Sum terminal gaps on the extensions with no count tie from
the prefix through the end. The sum must equal the prefix
gap times the number of all lifts, as used in §4 of the
[[theory/models_computation/tao_power_rate/L16159_percolation_on_neighbor_prefixes/_proof|proof]].

Use the change of measure of §5 with $a=2$, starting when
the gap first reaches three and ending at the first fall
below three or the horizon. On words that never start, use
weight one and zero increments. Check the pathwise upper
bound in (16), total mass one, the occurrence of exits and
the identity of the weighted square-gap increment with
five times the weighted number of moves during the test.

## Independent edge masks

At depth three (quick mode two), use probabilities $1/2$,
then the schedule $2/3,1,1$ truncated to the depth, then
the parent-dependent probability
$$
                  \frac{(1+g)^2}{2(1+(1+g)^2)}.
$$
This last choice gives a rational test of nonuniform edges.
For each schedule enumerate all 16,384 edge sets (quick mode
64), accumulating their exact probability by the connected
set of leaves. For every one of the 255 nonempty targets
(quick mode 15) compare connection by these masks with
binary recursion. Check $1\le RI_*\le2$ using the minimum
energy recursion of §2, including zero resistance. Compare
$I_*$ from above with the directly enumerated second moment
of the uniform target flow.

These finite identities test the stopping, indexing and
normalization conventions. They do not establish a limit,
the short-block probability bounds, or the arithmetic law
for the two integer labels.
