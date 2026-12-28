---
name: theory/models_computation/tao_power_rate/L15465_five_prime_covers_of_odd_predecessors/evidence
desc: |
  Check the covering classes, the two finite potentials,
  and the least-start exception bound by integer arithmetic.
tags: []
sources: []
created: 2026-12-26T08:23:12Z
updated: 2026-12-26T08:23:12Z
---

# theory/models_computation/tao_power_rate/L15465_five_prime_covers_of_odd_predecessors/evidence

[[theory/models_computation/tao_power_rate/L15465_five_prime_covers_of_odd_predecessors/_index|..]]

[[theory/models_computation/tao_power_rate/L15465_five_prime_covers_of_odd_predecessors/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15465_five_prime_covers_of_odd_predecessors/evidence/main.py
```
or add `--quick`. Both modes take about a second.

The [[theory/models_computation/tao_power_rate/L15465_five_prime_covers_of_odd_predecessors/_proof|proof]]
reduces all covers to six tests and all paths between
additional marks to bounded-cost searches. Both modes use
the repository tools and exact integer arithmetic. They
factor the order tests, enumerate covering assignments over
subsets, and check both potentials. They also verify the
32 small starts and the strict density margin.

As a separate control the program directly tests the
predecessors at gaps through 24 for odd representatives of
all the marked classes and for odd units below $2^{17}$
($2^{12}$ in quick mode). It compares the results with
membership in the computed sets. No least miss is known,
so there is no instance check of that conditional conclusion.
