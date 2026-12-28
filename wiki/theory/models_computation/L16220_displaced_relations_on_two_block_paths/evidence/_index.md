---
name: theory/models_computation/L16220_displaced_relations_on_two_block_paths/evidence
desc: |
  Check the variable depth, legal residue count, and growth
  of the unrestricted map.
tags: []
sources: []
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/models_computation/L16220_displaced_relations_on_two_block_paths/evidence

[[theory/models_computation/L16220_displaced_relations_on_two_block_paths/_index|..]]

[[theory/models_computation/L16220_displaced_relations_on_two_block_paths/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/L16220_displaced_relations_on_two_block_paths/evidence/main.py
~~~

Direct iteration counts legal residues and terminal residues
modulo powers of nine with two or eight choices per step. A second test
checks powers of 81 at the depth depending on the chosen
valuation, including powers of two at the endpoints.

The limits require the [[theory/models_computation/L16220_displaced_relations_on_two_block_paths/_proof|proof]].
