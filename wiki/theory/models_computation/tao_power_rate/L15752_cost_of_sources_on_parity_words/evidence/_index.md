---
name: theory/models_computation/tao_power_rate/L15752_cost_of_sources_on_parity_words/evidence
desc: |
  Match feasible functions to dual measures for small
  price tables. Compare singleton costs with exhaustive
  tests of suffix compatibility on integer starts.
tags: []
sources: []
created: 2026-12-27T09:59:25Z
updated: 2026-12-27T09:59:25Z
---

# theory/models_computation/tao_power_rate/L15752_cost_of_sources_on_parity_words/evidence

[[theory/models_computation/tao_power_rate/L15752_cost_of_sources_on_parity_words/_index|..]]

[[theory/models_computation/tao_power_rate/L15752_cost_of_sources_on_parity_words/evidence/main.py|main.py]]: ...

***

Run from the repository root with Python and the shared tools.
The full check takes a few seconds and uses exact fractions.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15752_cost_of_sources_on_parity_words/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15752_cost_of_sources_on_parity_words/evidence/main.py --quick
~~~

For the [[theory/models_computation/tao_power_rate/L15752_cost_of_sources_on_parity_words/_proof|two constructions]]
use every nonzero price vector with entries from zero through
two at depth one, three at depth two, and one at depth three.
That gives $8+255+255$ lists. Quick mode uses entries zero
through two at depths one and two, giving $8+80$ lists.

Extend the price demands down the prefix tree and check each
leaf bound and dual column. Independently assign every chosen
stop to a highest priced source. Build the function from
the mass continuing past each node. Check every original
row against the stopping indicators and require equality
of the primal and dual objectives. Scale the source vector
to maximum one and add one to the reward on each saturated
entry. This checks the residual term in the reward formula.

For each start in $[0,2^r)$ compare the optimum for one
source with the direct maximum over subsets of dates.
Determine incompatibility from the forward integer sites
reduced modulo the shorter power of two. For $1\le r\le7$
the maximum falls below the unrestricted sum over nonempty
suffixes for 234 of 254 words. Quick mode uses $r\le4$
and finds 19 of 30. These are finite certificates for
constructed instances. The general equivalence with a
height cap rests on the proof.
