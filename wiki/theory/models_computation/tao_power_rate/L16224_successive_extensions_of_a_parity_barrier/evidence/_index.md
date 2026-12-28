---
name: theory/models_computation/tao_power_rate/L16224_successive_extensions_of_a_parity_barrier/evidence
desc: |
  The threshold for successive additions, the entropy
  factor, and a direct check of the staged congruences.
tags: []
sources: []
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/models_computation/tao_power_rate/L16224_successive_extensions_of_a_parity_barrier/evidence

[[theory/models_computation/tao_power_rate/L16224_successive_extensions_of_a_parity_barrier/_index|..]]

[[theory/models_computation/tao_power_rate/L16224_successive_extensions_of_a_parity_barrier/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16224_successive_extensions_of_a_parity_barrier/evidence/main.py
~~~

Allow two seconds. The program bounds binary entropy by
rational series and tries every parity word in several
small examples. It compares staged matches with the
original progression indices, including a carry through
several sections.

The limits require the [[theory/models_computation/tao_power_rate/L16224_successive_extensions_of_a_parity_barrier/_proof|proof]].
