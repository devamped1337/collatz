---
name: theory/g0_cycles/L16055_paired_paths_in_translated_intervals/evidence
desc: |
  Check the fourth moment inequalities and the cost of each
  piece with rational bounds, then recover ordinary odd paths
  from the sum of their four phases.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g0_cycles/L16055_paired_paths_in_translated_intervals/evidence

[[theory/g0_cycles/L16055_paired_paths_in_translated_intervals/_index|..]]

[[theory/g0_cycles/L16055_paired_paths_in_translated_intervals/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/g0_cycles/L16055_paired_paths_in_translated_intervals/evidence/main.py
```
or add `--quick`. Both modes use Python integers, fractions,
and the repository tools. Allow a few seconds.

For the [proof](../_proof.md), both modes test (2)–(4),
the initial and square-root bounds, the logarithm enclosures
by the odd series in Section 5, the signs of the coefficients,
and the final exponents. The tests also recover the input
classes and check the distinct ordered differences and
possible partners modulo nine.

For every string of eight labels, or four in quick mode,
split it into four equal pieces. Use the phase sum to
choose $z$, start at $18z+1$, and check all the prescribed
valuations and boundary residues by ordinary iteration.
These tests cover $6561$ strings or $81$ in quick mode.
They do not test the ineffective separation threshold,
the imported theorems, or an instance of a nontrivial
positive integer cycle.
