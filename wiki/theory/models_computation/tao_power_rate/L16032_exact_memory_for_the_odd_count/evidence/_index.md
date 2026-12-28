---
name: theory/models_computation/tao_power_rate/L16032_exact_memory_for_the_odd_count/evidence
desc: |
  Compare all continuation rows with the proposed states.
  Recover the unreduced site from the reversed parity word.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16032_exact_memory_for_the_odd_count/evidence

[[theory/models_computation/tao_power_rate/L16032_exact_memory_for_the_odd_count/_index|..]]

[[theory/models_computation/tao_power_rate/L16032_exact_memory_for_the_odd_count/evidence/main.py|main.py]]: ...

***

From the repository root run
~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16032_exact_memory_for_the_odd_count/evidence/main.py
~~~
Allow a few seconds. This uses the shared checker and
exact Python integers. Include every word and every
cut for lengths one through twelve, or through seven
with `--quick`.

For [[theory/models_computation/tao_power_rate/L16032_exact_memory_for_the_odd_count/_index|L16032]]
form the suffix tables by direct iteration of full
words. Recover each state from the unique minimum of
its row and its location. Require identical tables
within a state, and compare the counts of distinct
tables and states. The peak counts in order of length
are $2,3,4,5,8,10,13,20,27,36,51,73$.

At each prefix compare its actual site with the sum
over reversed departures computed modulo the power of
three. These tests cover the finite identifications.
They do not establish an entropy rate or a limiting
space bound.
