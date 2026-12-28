---
name: theory/g0_cycles/L16226_paired_sites_on_a_short_odd_interval/evidence
desc: |
  Small minima, forward classes, and the integer powers
  in both path counts.
tags: []
sources: []
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/g0_cycles/L16226_paired_sites_on_a_short_odd_interval/evidence

[[theory/g0_cycles/L16226_paired_sites_on_a_short_odd_interval/_index|..]]

[[theory/g0_cycles/L16226_paired_sites_on_a_short_odd_interval/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L16226_paired_sites_on_a_short_odd_interval/evidence/main.py
~~~

Allow fifteen seconds. The run checks every small odd
start and all classes modulo 32. It computes the paired
prefix with multiplicity through the first failed square
test and the single continuation over 400 phase cells.
The counts use the paper's verifier.

The limits require the [[theory/g0_cycles/L16226_paired_sites_on_a_short_odd_interval/_proof|proof]].
