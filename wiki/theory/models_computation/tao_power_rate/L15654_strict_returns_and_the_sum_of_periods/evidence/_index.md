---
name: theory/models_computation/tao_power_rate/L15654_strict_returns_and_the_sum_of_periods/evidence
desc: |
  Check strict returns by their middle words, verify the
  relative size by products, and compare direct marked
  first visits with the reflected walk iteration.
tags: []
sources: []
created: 2026-12-26T23:13:35Z
updated: 2026-12-26T23:13:35Z
---

# theory/models_computation/tao_power_rate/L15654_strict_returns_and_the_sum_of_periods/evidence

[[theory/models_computation/tao_power_rate/L15654_strict_returns_and_the_sum_of_periods/_index|..]]

[[theory/models_computation/tao_power_rate/L15654_strict_returns_and_the_sum_of_periods/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15654_strict_returns_and_the_sum_of_periods/evidence/main.py
```
or add `--quick`. Both modes use exact integers and rationals.
Allow a few seconds for the full run and about one second
for the shorter run.

For each even $4\le p\le14$ replay the shortcut on every
positive start through $2^p$. Check strictness against the
weak middle word and odd last departure. On strict returns
test [[theory/models_computation/tao_power_rate/L15654_strict_returns_and_the_sum_of_periods/_proof|L15654 (4)]]
at $g=0$, the residue $w\equiv5\bmod6$ and that the
observed relative size exceeds one. In quick mode use
$p\le8$.

For targets $5,11,17,23$ and $5\le m\le10$ use the cutoff
$2^m$ with heights zero through five. Follow each start to
the target or one within 500 dates, failing on an undecided
start. Equation (8) at $B=m$ is a finite sum through $6m$
since $\gamma>1/6$. Compute its signed terms with the
reflection formula and the product of individual odd factors,
using $\varphi(q)=q$. Compare with the direct first-visit
sum using the slope and endpoint instead. In quick mode
use $m\le7$.

| Cases | Full | Quick |
| --- | ---: | ---: |
| Starts with multiplicity | 21840 | 336 |
| Strict returns | 196 | 8 |
| Marked identities | 144 | 72 |
| Nonzero signed terms | 2392 | 435 |

The targets are ordinary transient sites. No extra cycle,
infinite series or uniform lower bound is tested.
