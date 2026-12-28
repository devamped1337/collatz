---
name: theory/models_computation/L16218_longest_chains_of_two_blocks/evidence
desc: |
  Compare chain lengths with minima obtained by residue
  enumeration for four bases.
tags: []
sources: []
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/models_computation/L16218_longest_chains_of_two_blocks/evidence

[[theory/models_computation/L16218_longest_chains_of_two_blocks/_index|..]]

[[theory/models_computation/L16218_longest_chains_of_two_blocks/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/L16218_longest_chains_of_two_blocks/evidence/main.py
~~~

The checks group heights by following the predecessor map.
Independently, each binary word gives one residue for its start.
The tests include rows with all roots below a cutoff retained,
the case of an empty selection, and denominator two where
every initial height works.

The limits require the [[theory/models_computation/L16218_longest_chains_of_two_blocks/_proof|proof]].
